#!/usr/bin/env python3
"""Unit tests for ``bin/agents-shared check``.

The tests build a throw-away home directory under ``tempfile`` and feed the
checker a fake ``orca bot tools`` runner, so nothing on the real machine is
read or written and no process is spawned.
"""

from __future__ import annotations

import importlib.machinery
import importlib.util
import json
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "bin" / "agents-shared"


def load_module():
    loader = importlib.machinery.SourceFileLoader("agents_shared_cli", str(SCRIPT))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return module


ash = load_module()


class Fixture:
    """A synthetic home directory plus a fake orca runner."""

    def __init__(self, root: Path):
        self.root = root
        self.home = root / "home"
        self.repo = root / "repo"
        (self.repo / "mcp").mkdir(parents=True)
        self.home.mkdir()
        self.orca: dict[str, dict] = {}
        self.bot_dirs: dict[str, str] = {}

    # -- registry ---------------------------------------------------------
    def registry(self, filename: str, body: str) -> Path:
        path = self.repo / "mcp" / filename
        path.write_text(textwrap.dedent(body).lstrip(), encoding="utf-8")
        return path

    # -- bots -------------------------------------------------------------
    def bot(self, name: str, agent: str, dirname: str | None = None) -> None:
        dirname = dirname or name.lower().replace(" ", "-")
        self.bot_dirs[name] = dirname
        bot_home = self.home / ".orca" / "bots" / dirname
        bot_home.mkdir(parents=True)
        (bot_home / "bot.json").write_text(
            json.dumps({"name": name, "agent": agent}), encoding="utf-8"
        )

    def bot_tools(self, bot_name: str, servers: list[dict]) -> None:
        bot_home = self.home / ".orca" / "bots" / self.bot_dirs[bot_name]
        path = bot_home / ".orca" / "bot-tools.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"servers": servers}), encoding="utf-8")

    def orca_result(
        self,
        bot_name: str,
        own: list[dict] | None = None,
        inherited: list[dict] | None = None,
        problems: dict | None = None,
    ) -> None:
        self.orca[bot_name] = {
            "own": own or [],
            "inherited": inherited or [],
            "problems": problems or {},
        }

    # -- agent configs ----------------------------------------------------
    def codex(self, body: str) -> None:
        path = self.home / ".codex" / "config.toml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(body).lstrip(), encoding="utf-8")

    def pi(self, servers: dict) -> None:
        path = self.home / ".pi" / "agent" / "mcp.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"mcpServers": servers}), encoding="utf-8")

    def hermes(self, servers: dict) -> None:
        path = self.home / ".hermes" / "config.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        lines = ["mcp_servers:"]
        for name, cfg in servers.items():
            lines.append(f"  {name}:")
            for key, value in cfg.items():
                if isinstance(value, list):
                    lines.append(f"    {key}:")
                    for item in value:
                        lines.append(f"      - {item}")
                else:
                    lines.append(f"    {key}: {value}")
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # -- run --------------------------------------------------------------
    def runner(self, bot_name: str):
        if bot_name not in self.orca:
            raise AssertionError(f"unexpected orca call for {bot_name!r}")
        return self.orca[bot_name]

    def run(self, *, now=None):
        return ash.run_check(
            self.repo, self.home, self.runner, now=now
        )


class CheckTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.fx = Fixture(Path(self._tmp.name))

    def kinds(self, result) -> list[str]:
        return [finding.kind for finding in result.findings]

    def findings(self, result, kind: str):
        return [f for f in result.findings if f.kind == kind]


class EmptyRegistryTest(CheckTestCase):
    def test_empty_registry_with_no_deployments_is_clean(self):
        self.fx.bot("Claude Code", "claude")
        self.fx.orca_result("Claude Code")
        self.fx.codex("")
        self.fx.pi({})
        self.fx.hermes({})

        result = self.fx.run()

        self.assertEqual(result.exit_code, 0, result.errors)
        self.assertEqual(result.findings, [])
        self.assertEqual(result.registry, [])

    def test_empty_registry_reports_deployments_as_unregistered(self):
        self.fx.bot("Claude Code", "claude")
        self.fx.bot_tools("Claude Code", [{"name": "hindsight", "url": "http://127.0.0.1:9177/mcp"}])
        self.fx.orca_result(
            "Claude Code",
            own=[{"name": "hindsight", "detail": "http://127.0.0.1:9177/mcp"}],
        )

        result = self.fx.run()

        self.assertEqual(result.exit_code, 1)
        unregistered = self.findings(result, "unregistered")
        self.assertEqual(len(unregistered), 1)
        self.assertEqual(unregistered[0].name, "hindsight")
        self.assertEqual(unregistered[0].agents, ("claude",))
        self.assertTrue(unregistered[0].fingerprint.startswith("sha256:"))

    def test_empty_registry_with_no_bots_is_clean(self):
        result = self.fx.run()
        self.assertEqual(result.exit_code, 0)
        self.assertEqual(result.findings, [])


class DuplicateEndpointTest(CheckTestCase):
    def test_same_url_under_two_names_is_a_duplicate(self):
        self.fx.bot("Claude Code", "claude")
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Claude Code")
        self.fx.orca_result("Pi")
        self.fx.pi(
            {
                "alpha": {"url": "http://127.0.0.1:9177/mcp"},
                "beta": {"url": "http://127.0.0.1:9177/mcp"},
            }
        )

        result = self.fx.run()

        duplicates = self.findings(result, "duplicate_endpoint")
        self.assertEqual(len(duplicates), 1, self.kinds(result))
        self.assertEqual(duplicates[0].fingerprint, ash.endpoint_fingerprint("http://127.0.0.1:9177/mcp", None))
        self.assertIn("alpha", duplicates[0].name)
        self.assertIn("beta", duplicates[0].name)

    def test_same_command_and_args_under_two_names_is_a_duplicate(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.pi(
            {
                "one": {"command": "/usr/bin/tool", "args": ["serve", "--mcp"]},
                "two": {"command": "/usr/bin/tool", "args": ["serve", "--mcp"]},
            }
        )

        result = self.fx.run()

        self.assertEqual(len(self.findings(result, "duplicate_endpoint")), 1)
        self.assertEqual(result.exit_code, 1)

    def test_different_endpoints_are_not_duplicates(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.pi(
            {
                "one": {"command": "/usr/bin/tool", "args": ["serve"]},
                "two": {"command": "/usr/bin/tool", "args": ["serve", "--mcp"]},
            }
        )

        result = self.fx.run()

        self.assertEqual(self.findings(result, "duplicate_endpoint"), [])
        self.assertEqual(len(self.findings(result, "unregistered")), 2)

    def test_registry_duplicate_by_endpoint_not_name(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.registry(
            "alpha.toml",
            """
            name = "alpha"
            transport = "http"
            url = "http://127.0.0.1:9177/mcp"
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """,
        )
        self.fx.registry(
            "beta.toml",
            """
            name = "beta"
            transport = "http"
            url = "http://127.0.0.1:9177/mcp"
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """,
        )

        result = self.fx.run()

        duplicates = self.findings(result, "duplicate_endpoint")
        self.assertEqual(len(duplicates), 1)
        self.assertEqual(duplicates[0].scope, "registry")


class ScopeMismatchTest(CheckTestCase):
    def _registry(self, agents: str):
        self.fx.registry(
            "yt-dev.toml",
            f"""
            name = "yt-dev"
            transport = "stdio"
            command = "/home/user/.hermes/bin/yt-dev-mcp"
            args = []
            agents = {agents}
            enabled_tools = []
            version = "1.2.3"
            risk = "low"
            """,
        )

    def test_registry_scope_narrower_than_deployment(self):
        self._registry('["codex"]')
        self.fx.bot("Codex", "codex")
        self.fx.bot("Claude Code", "claude")
        self.fx.orca_result("Codex")
        self.fx.orca_result("Claude Code")
        self.fx.bot_tools(
            "Claude Code",
            [{"name": "yt-dev", "command": "/home/user/.hermes/bin/yt-dev-mcp", "args": []}],
        )
        self.fx.codex(
            """
            [mcp_servers.yt-dev]
            command = "/home/user/.hermes/bin/yt-dev-mcp"
            """
        )

        result = self.fx.run()

        scope = self.findings(result, "scope_mismatch")
        self.assertEqual(len(scope), 1, self.kinds(result))
        self.assertEqual(scope[0].name, "yt-dev")
        self.assertEqual(scope[0].agents, ("claude", "codex"))
        self.assertIn("beyond scope", scope[0].detail)
        self.assertEqual(self.findings(result, "unregistered"), [])
        self.assertEqual(result.exit_code, 1)

    def test_registry_scope_wider_than_deployment(self):
        self._registry('["codex", "pi"]')
        self.fx.bot("Codex", "codex")
        self.fx.orca_result("Codex")
        self.fx.codex(
            """
            [mcp_servers.yt-dev]
            command = "/home/user/.hermes/bin/yt-dev-mcp"
            """
        )

        result = self.fx.run()

        scope = self.findings(result, "scope_mismatch")
        self.assertEqual(len(scope), 1)
        self.assertIn("not deployed on: pi", scope[0].detail)

    def test_matching_scope_is_clean(self):
        self._registry('["codex"]')
        self.fx.bot("Codex", "codex")
        self.fx.orca_result("Codex")
        self.fx.codex(
            """
            [mcp_servers.yt-dev]
            command = "/home/user/.hermes/bin/yt-dev-mcp"
            """
        )

        result = self.fx.run()

        self.assertEqual(self.kinds(result), [])
        self.assertEqual(result.exit_code, 0)
        self.assertTrue(result.registry[0].matched)


class ReadFailureTest(CheckTestCase):
    def test_malformed_codex_toml_is_exit_2(self):
        self.fx.bot("Codex", "codex")
        self.fx.orca_result("Codex")
        self.fx.codex("this is [not valid toml")

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        self.assertTrue(any(e["source"] == "codex-config" for e in result.errors))

    def test_malformed_pi_json_is_exit_2(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        path = self.fx.home / ".pi" / "agent" / "mcp.json"
        path.parent.mkdir(parents=True)
        path.write_text("{not json", encoding="utf-8")

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        self.assertTrue(any(e["source"] == "pi-config" for e in result.errors))

    def test_orca_read_error_is_exit_2(self):
        self.fx.bot("Pi", "pi")

        def broken(_name):
            raise ash.ReadError("orca executable not found: orca")

        result = ash.run_check(self.fx.repo, self.fx.home, broken)

        self.assertEqual(result.exit_code, 2)
        self.assertTrue(any(e["source"] == "orca:Pi" for e in result.errors))
        self.assertFalse(result.bots[0].orca_ok)

    def test_unreadable_bot_json_is_exit_2(self):
        bot_home = self.fx.home / ".orca" / "bots" / "broken"
        bot_home.mkdir(parents=True)
        (bot_home / "bot.json").write_text("{bad", encoding="utf-8")

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        self.assertTrue(any(e["source"] == "bot:broken" for e in result.errors))

    def test_missing_configs_are_warnings_not_errors(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")

        result = self.fx.run()

        self.assertEqual(result.exit_code, 0)
        self.assertEqual(result.errors, [])
        self.assertTrue(any(w["source"] == "codex-config" for w in result.warnings))


class RegistryEntryTest(CheckTestCase):
    def test_registered_but_not_deployed(self):
        self.fx.registry(
            "ghost.toml",
            """
            name = "ghost"
            transport = "http"
            url = "https://example.invalid/mcp"
            agents = ["pi"]
            enabled_tools = []
            version = "0.1.0"
            risk = "low"
            """,
        )

        result = self.fx.run()

        missing = self.findings(result, "registered_not_deployed")
        self.assertEqual(len(missing), 1)
        self.assertEqual(missing[0].name, "ghost")
        self.assertEqual(result.exit_code, 1)

    def test_registered_name_with_different_endpoint_is_deployed_unregistered(self):
        self.fx.registry(
            "yt-dev.toml",
            """
            name = "yt-dev"
            transport = "stdio"
            command = "/old/yt-dev-mcp"
            args = []
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """,
        )
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.pi({"yt-dev": {"command": "/new/yt-dev-mcp"}})

        result = self.fx.run()

        self.assertEqual(len(self.findings(result, "deployed_unregistered")), 1)
        self.assertEqual(self.findings(result, "registered_not_deployed")[0].name, "yt-dev")

    def test_expect_sha256_mismatch(self):
        self.fx.registry(
            "yt-dev.toml",
            """
            name = "yt-dev"
            transport = "stdio"
            command = "/home/user/yt-dev-mcp"
            args = []
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            expect_sha256 = "0000000000000000000000000000000000000000000000000000000000000000"
            risk = "low"
            """,
        )
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.pi({"yt-dev": {"command": "/home/user/yt-dev-mcp"}})

        result = self.fx.run()

        mismatches = self.findings(result, "endpoint_hash_mismatch")
        self.assertEqual(len(mismatches), 1)
        self.assertEqual(mismatches[0].name, "yt-dev")

    def test_invalid_registry_entry_is_read_error(self):
        self.fx.registry(
            "bad.toml",
            """
            name = "bad"
            transport = "http"
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """,
        )

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        self.assertTrue(any(e["source"] == "registry:bad.toml" for e in result.errors))

    def test_same_name_with_two_endpoints_is_registry_error(self):
        self.fx.registry(
            "alpha.toml",
            """
            name = "alpha"
            transport = "http"
            url = "http://127.0.0.1:9177/mcp"
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """,
        )
        self.fx.registry(
            "alpha-other.toml",
            """
            name = "alpha"
            transport = "http"
            url = "http://127.0.0.1:9177/mcp/other"
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """,
        )

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        errors = [e for e in result.errors if e["source"].startswith("registry:")]
        self.assertEqual(len(errors), 1, result.errors)
        self.assertIn("maps to several endpoints", errors[0]["message"])
        # Only the first entry survives; the conflicting one is not silently
        # treated as a valid registered-but-not-deployed entry.
        self.assertEqual([e.name for e in result.registry], ["alpha"])

    def test_exact_duplicate_registry_entry_is_error(self):
        body = """
            name = "alpha"
            transport = "http"
            url = "http://127.0.0.1:9177/mcp"
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """
        self.fx.registry("alpha.toml", body)
        self.fx.registry("alpha-copy.toml", body)

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        errors = [e for e in result.errors if e["source"].startswith("registry:")]
        self.assertEqual(len(errors), 1, result.errors)
        self.assertIn("duplicate registry entry", errors[0]["message"])
        self.assertEqual(len(result.registry), 1)

    def test_same_name_and_endpoint_under_two_names_is_still_a_warning(self):
        # Different names sharing one endpoint is a drift finding, not a
        # malformed registry: duplication detection is by fingerprint.
        self.fx.registry(
            "alpha.toml",
            """
            name = "alpha"
            transport = "http"
            url = "http://127.0.0.1:9177/mcp"
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """,
        )
        self.fx.registry(
            "beta.toml",
            """
            name = "beta"
            transport = "http"
            url = "http://127.0.0.1:9177/mcp"
            agents = ["pi"]
            enabled_tools = []
            version = "1.0.0"
            risk = "low"
            """,
        )

        result = self.fx.run()

        self.assertEqual(result.exit_code, 1)
        self.assertEqual(result.errors, [])
        self.assertEqual(len(self.findings(result, "duplicate_endpoint")), 1)


class OrcaProblemsTest(CheckTestCase):
    def test_orca_problems_become_health_findings(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi", problems={"exa": "needs a sign-in"})

        result = self.fx.run()

        health = self.findings(result, "health_problem")
        self.assertEqual(len(health), 1)
        self.assertIn("needs a sign-in", health[0].detail)
        self.assertEqual(result.exit_code, 1)


class ReadOnlyTest(CheckTestCase):
    def test_check_does_not_modify_any_source(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.pi({"yt-dev": {"command": "/home/user/yt-dev-mcp"}})
        self.fx.codex(
            """
            [mcp_servers.yt-dev]
            command = "/home/user/yt-dev-mcp"
            """
        )
        self.fx.hermes({"context7": {"url": "https://mcp.context7.com/mcp"}})

        before = {
            path: (path.read_bytes(), path.stat().st_mtime_ns)
            for path in self.fx.home.rglob("*")
            if path.is_file()
        }
        self.fx.run()
        after = {
            path: (path.read_bytes(), path.stat().st_mtime_ns)
            for path in self.fx.home.rglob("*")
            if path.is_file()
        }

        self.assertEqual(before, after)


class OutputTest(CheckTestCase):
    def test_json_output_is_serialisable_and_reports_summary(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.pi({"alpha": {"url": "http://127.0.0.1:1/mcp"}})

        result = self.fx.run()
        payload = ash.result_to_dict(result)
        text = json.dumps(payload, ensure_ascii=False)

        self.assertIn("unregistered", text)
        self.assertEqual(payload["exit_code"], 1)
        self.assertEqual(payload["summary"]["by_kind"], {"unregistered": 1})
        self.assertTrue(payload["read_only"])
        self.assertEqual(payload["schema"], ash.SCHEMA_VERSION)

    def test_text_output_mentions_drift_and_exit_code(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.pi({"alpha": {"url": "http://127.0.0.1:1/mcp"}})

        result = self.fx.run()
        rendered = ash.render_text(result)

        self.assertIn("未登记", rendered)
        self.assertIn("结论", rendered)
        self.assertIn("exit 1", rendered)


class FingerprintTest(unittest.TestCase):
    def test_fingerprint_ignores_names_and_env(self):
        first = ash.endpoint_fingerprint(None, "/usr/bin/tool", ["serve", "--mcp"])
        second = ash.endpoint_fingerprint(None, "/usr/bin/tool", ("serve", "--mcp"))
        self.assertEqual(first, second)
        self.assertNotEqual(
            first, ash.endpoint_fingerprint(None, "/usr/bin/tool", ["serve"])
        )

    def test_url_and_command_fingerprints_differ(self):
        url = ash.endpoint_fingerprint("http://127.0.0.1:9177/mcp", None)
        command = ash.endpoint_fingerprint(None, "http://127.0.0.1:9177/mcp")
        self.assertNotEqual(url, command)


if __name__ == "__main__":
    unittest.main()
