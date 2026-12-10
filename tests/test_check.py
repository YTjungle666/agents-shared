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
        # id -> {"name", "agent"} as Orca would report them.  Live bots are
        # added here; stale_bot() deliberately leaves its bot out.
        self.bot_list: dict[str, dict] = {}
        self.bot_list_error: Exception | None = None
        self.bot_list_empty = False
        self._next_id = 0

    # -- registry ---------------------------------------------------------
    def registry(self, filename: str, body: str) -> Path:
        path = self.repo / "mcp" / filename
        path.write_text(textwrap.dedent(body).lstrip(), encoding="utf-8")
        return path

    # -- bots -------------------------------------------------------------
    def _new_id(self) -> str:
        self._next_id += 1
        return f"00000000-0000-0000-0000-{self._next_id:012d}"

    def bot(
        self,
        name: str,
        agent: str,
        dirname: str | None = None,
        *,
        bot_id: str | None = None,
    ) -> str:
        dirname = dirname or name.lower().replace(" ", "-")
        self.bot_dirs[name] = dirname
        bot_id = bot_id or self._new_id()
        bot_home = self.home / ".orca" / "bots" / dirname
        bot_home.mkdir(parents=True)
        (bot_home / "bot.json").write_text(
            json.dumps({"id": bot_id, "name": name, "agent": agent}),
            encoding="utf-8",
        )
        self.bot_list[bot_id] = {"id": bot_id, "name": name, "agent": agent}
        return bot_id

    def bot_tools(self, bot_name: str, servers: list[dict]) -> None:
        bot_home = self.home / ".orca" / "bots" / self.bot_dirs[bot_name]
        path = bot_home / ".orca" / "bot-tools.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"servers": servers}), encoding="utf-8")

    def bot_home(self, bot_name: str) -> Path:
        return self.home / ".orca" / "bots" / self.bot_dirs[bot_name]

    # -- skills -----------------------------------------------------------
    def canonical_skill(self, name: str) -> Path:
        path = self.repo / "skills" / name / "SKILL.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"# {name}\n", encoding="utf-8")
        return path

    def landed_skill(self, bot_name: str, name: str, *, chain: str | None = None) -> Path:
        """Create a skill in a bot home's skills/, optionally linked into chain."""

        landed = self.bot_home(bot_name) / "skills" / name
        landed.mkdir(parents=True, exist_ok=True)
        (landed / "SKILL.md").write_text(f"# {name}\n", encoding="utf-8")
        if chain:
            chain_dir = self.bot_home(bot_name) / chain
            chain_dir.mkdir(parents=True, exist_ok=True)
            link = chain_dir / name
            if not link.exists():
                link.symlink_to(landed, target_is_directory=True)
        return landed

    def owner_skills(self, agent: str, names: list[str]) -> None:
        root = self.home / (".hermes" if agent == "hermes" else ".codex") / "skills"
        for name in names:
            path = root / name
            path.mkdir(parents=True, exist_ok=True)
            (path / "SKILL.md").write_text(f"# {name}\n", encoding="utf-8")

    def pi_trust(self, path: str, allowed: bool = True) -> None:
        target = self.home / ".pi" / "agent" / "trust.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps({path: allowed}), encoding="utf-8")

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

    def hermes(self, servers: dict, external_dirs: list[str] | None = None) -> None:
        path = self.home / ".hermes" / "config.yaml"
        path.parent.mkdir(parents=True, exist_ok=True)
        lines = []
        if external_dirs is not None:
            lines.append("skills:")
            lines.append("  external_dirs:")
            for item in external_dirs:
                lines.append(f"    - {item}")
        lines.append("mcp_servers:")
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
        result = self.orca[bot_name]
        if result is None:
            raise ash.UnknownBotError(f"No bot named {bot_name}")
        return result

    def bot_list_runner(self):
        if self.bot_list_error is not None:
            raise self.bot_list_error
        bots = [] if self.bot_list_empty else list(self.bot_list.values())
        return {"bots": bots}

    def run(self, *, now=None):
        return ash.run_check(
            self.repo,
            self.home,
            self.runner,
            bot_list_runner=self.bot_list_runner,
            now=now,
        )

    def stale_bot(self, name: str, agent: str, dirname: str | None = None) -> str:
        """A bot home that exists but that Orca no longer lists.

        The home is written with an id, but that id is left out of the
        simulated ``orca bot list`` output, exactly like a deleted bot.
        """

        bot_id = self.bot(name, agent, dirname)
        self.bot_list.pop(bot_id, None)
        self.orca[name] = None  # per-bot fallback also reports it unknown
        return bot_id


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


class SkillsCheckTest(CheckTestCase):
    def _setup_claude(self) -> None:
        self.fx.bot("Claude Code", "claude")
        self.fx.orca_result("Claude Code")

    def test_canonical_skill_visible_through_bot_home_chain(self):
        self._setup_claude()
        self.fx.canonical_skill("shared-skill")
        self.fx.landed_skill("Claude Code", "shared-skill", chain=".claude/skills")

        result = self.fx.run()

        self.assertEqual(result.exit_code, 0, result.findings)
        matrix = result.skills.matrix()
        self.assertIn("shared-skill", matrix)
        self.assertIn("claude", matrix["shared-skill"])
        sources = {entry["source"] for entry in matrix["shared-skill"]["claude"]}
        self.assertEqual(sources, {"bot-home", "bot-home-chain"})
        # Session visibility must never be claimed from a static scan.
        for entry in matrix["shared-skill"]["claude"]:
            self.assertEqual(entry["session"], "unknown")

    def test_canonical_skill_nobody_can_read_is_distribution_failure(self):
        self._setup_claude()
        self.fx.canonical_skill("orphan")

        result = self.fx.run()

        failures = [f for f in result.findings if f.kind == "skill_not_distributed"]
        self.assertEqual([f.name for f in failures], ["orphan"])
        self.assertEqual(result.exit_code, 1)

    def test_visible_skill_missing_from_canonical_is_unregistered(self):
        self._setup_claude()
        self.fx.landed_skill("Claude Code", "local-only", chain=".claude/skills")

        result = self.fx.run()

        unregistered = [f for f in result.findings if f.kind == "skill_unregistered"]
        self.assertEqual([f.name for f in unregistered], ["local-only"])
        self.assertEqual(unregistered[0].agents, ("claude",))
        self.assertEqual(result.exit_code, 1)

    def test_landed_but_missing_from_chain_is_chain_missing(self):
        self._setup_claude()
        self.fx.canonical_skill("stranded")
        self.fx.landed_skill("Claude Code", "stranded")  # no chain link

        result = self.fx.run()

        gaps = [f for f in result.findings if f.kind == "skill_chain_missing"]
        self.assertEqual([f.name for f in gaps], ["stranded"])
        # The skill is still on disk but not visible, so it is also a
        # distribution failure.
        self.assertTrue(
            any(f.kind == "skill_not_distributed" and f.name == "stranded" for f in result.findings)
        )
        self.assertEqual(result.exit_code, 1)

    def test_broken_symlink_is_reported_as_broken_chain(self):
        self._setup_claude()
        self.fx.canonical_skill("ghost")
        chain = self.fx.bot_home("Claude Code") / ".claude" / "skills"
        chain.mkdir(parents=True)
        (chain / "ghost").symlink_to(
            self.fx.bot_home("Claude Code") / "skills" / "gone"
        )

        result = self.fx.run()

        views = [v for v in result.skills.views if v.name == "ghost"]
        self.assertTrue(views)
        self.assertTrue(all(v.chain == "broken" for v in views))
        self.assertTrue(
            any(f.kind == "skill_not_distributed" and f.name == "ghost" for f in result.findings)
        )

    def test_hermes_external_dirs_make_skills_visible(self):
        self.fx.bot("Hermes", "hermes")
        self.fx.orca_result("Hermes")
        self.fx.canonical_skill("via-external")
        external = self.fx.root / "external-skills"
        (external / "via-external").mkdir(parents=True)
        (external / "via-external" / "SKILL.md").write_text("# x\n", encoding="utf-8")
        self.fx.hermes({}, external_dirs=[str(external)])

        result = self.fx.run()

        matrix = result.skills.matrix()
        self.assertIn("via-external", matrix)
        sources = {entry["source"] for entry in matrix["via-external"]["hermes"]}
        self.assertEqual(sources, {"external_dirs"})
        self.assertEqual(result.skills.external_dirs, [str(external)])
        self.assertEqual(result.exit_code, 0, result.findings)

    def test_pi_chain_counts_only_when_bot_home_is_trusted(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.canonical_skill("pi-skill")
        self.fx.landed_skill("Pi", "pi-skill", chain=".agents/skills")

        untrusted = self.fx.run()
        self.assertEqual(untrusted.skills.pi_trusted_bots, {"Pi": False})
        self.assertEqual(
            [f.name for f in untrusted.findings if f.kind == "skill_not_distributed"],
            ["pi-skill"],
        )

        self.fx.pi_trust(str(self.fx.home / ".orca" / "bots"))
        trusted = self.fx.run()
        self.assertEqual(trusted.skills.pi_trusted_bots, {"Pi": True})
        self.assertEqual(trusted.exit_code, 0, trusted.findings)
        self.assertIn("pi", trusted.skills.matrix()["pi-skill"])

    def test_owner_skills_are_listed_but_not_drift(self):
        self.fx.bot("Hermes", "hermes")
        self.fx.orca_result("Hermes")
        self.fx.owner_skills("hermes", ["local-a", "local-b"])

        result = self.fx.run()

        self.assertEqual(sorted(result.skills.owner_only), ["local-a", "local-b"])
        self.assertEqual(result.findings, [])
        self.assertEqual(result.exit_code, 0)

    def test_skills_section_in_json(self):
        self._setup_claude()
        self.fx.canonical_skill("json-skill")
        self.fx.landed_skill("Claude Code", "json-skill", chain=".claude/skills")

        payload = ash.result_to_dict(self.fx.run())

        self.assertIn("skills", payload)
        self.assertEqual(payload["skills"]["session_visibility"], "unknown")
        self.assertIn("json-skill", payload["skills"]["matrix"])
        self.assertIn("json-skill", payload["skills"]["visible_shared"])
        self.assertEqual(payload["summary"]["skills"], 1)


class StaleBotTest(CheckTestCase):
    def test_stale_bot_home_is_warning_not_exit_2(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.stale_bot("依赖更新", "codex")

        result = self.fx.run()

        self.assertEqual(result.exit_code, 0, result.errors)
        self.assertEqual(result.errors, [])
        stale_warnings = [w for w in result.warnings if "stale bot home" in w["message"]]
        self.assertEqual(len(stale_warnings), 1)
        self.assertIn("依赖更新", stale_warnings[0]["source"])
        by_name = {bot.name: bot for bot in result.bots}
        self.assertTrue(by_name["依赖更新"].stale)
        self.assertFalse(by_name["Pi"].stale)
        # The live bot still contributes observations.
        self.assertEqual([b.name for b in result.bots if b.orca_ok], ["Pi"])

    def test_stale_bot_home_does_not_contribute_deployments(self):
        self.fx.bot("Codex", "codex")
        self.fx.orca_result("Codex")
        self.fx.stale_bot("依赖更新", "codex")
        self.fx.codex(
            """
            [mcp_servers.codegraph]
            command = "/usr/bin/codegraph"
            """
        )
        # A stale home with a landed MCP file must not invent drift.
        self.fx.bot_tools("依赖更新", [{"name": "stale-only", "url": "http://127.0.0.1:1/mcp"}])

        result = self.fx.run()

        names = {next(iter(group.names)) for group in result.observed}
        self.assertEqual(names, {"codegraph"})
        # The stale home's server must not appear anywhere.
        self.assertNotIn("stale-only", {f.name for f in result.findings})
        self.assertEqual(result.errors, [])

    def test_genuine_orca_read_error_is_still_exit_2(self):
        self.fx.bot("Pi", "pi")

        def broken(_name):
            raise ash.ReadError("timed out after 30s")

        result = ash.run_check(
            self.fx.repo,
            self.fx.home,
            broken,
            bot_list_runner=self.fx.bot_list_runner,
        )

        self.assertEqual(result.exit_code, 2)
        self.assertTrue(any(e["source"] == "orca:Pi" for e in result.errors))

    def test_all_bots_stale_is_exit_2_not_false_green(self):
        # Regression for the fake-green: every bot home is stale, so nothing
        # gets checked.  A green exit 0 here would be a lie.
        self.fx.stale_bot("Alpha", "claude")
        self.fx.stale_bot("Beta", "pi")

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        self.assertTrue(all(bot.stale for bot in result.bots))
        self.assertTrue(
            any(
                "bot list returned 0 bots" in e["message"] for e in result.errors
            ),
            result.errors,
        )
        self.assertIn("读取失败", ash.render_text(result))

    def test_bot_list_empty_while_homes_exist_is_exit_2(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.bot_list_empty = True

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        errors = [e for e in result.errors if e["source"] == "bot-list"]
        self.assertEqual(len(errors), 1)
        self.assertIn("bot list returned 0 bots", errors[0]["message"])

    def test_bot_list_failure_is_exit_2(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.bot_list_error = ash.ReadError("timed out after 30s")

        result = self.fx.run()

        self.assertEqual(result.exit_code, 2)
        errors = [e for e in result.errors if e["source"] == "bot-list"]
        self.assertEqual(len(errors), 1)
        self.assertIn("bot list failed", errors[0]["message"])

    def test_partial_stale_reports_id_and_keeps_checking_live_bots(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        stale_id = self.fx.stale_bot("依赖更新", "codex")
        self.fx.canonical_skill("visible")
        self.fx.landed_skill("Pi", "visible", chain=".agents/skills")
        self.fx.pi_trust(str(self.fx.home / ".orca" / "bots"))

        result = self.fx.run()

        # A live bot still produced a conclusion, so this is not exit 2.
        self.assertEqual(result.errors, [])
        self.assertEqual(result.exit_code, 0, result.findings)
        by_name = {bot.name: bot for bot in result.bots}
        self.assertTrue(by_name["依赖更新"].stale)
        self.assertEqual(by_name["依赖更新"].id, stale_id)
        self.assertIn(stale_id, by_name["依赖更新"].stale_reason)
        self.assertFalse(by_name["Pi"].stale)
        warning = next(w for w in result.warnings if "依赖更新" in w["source"])
        self.assertIn(stale_id, warning["message"])
        rendered = ash.render_text(result)
        self.assertIn(stale_id, rendered)
        payload = ash.result_to_dict(result)
        stale_bot = next(b for b in payload["bots"] if b["name"] == "依赖更新")
        self.assertEqual(stale_bot["id"], stale_id)
        self.assertTrue(stale_bot["stale"])

    def test_bot_home_without_id_is_treated_as_stale(self):
        self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        # Rewrite bot.json without an id: it cannot be matched to bot list.
        path = self.fx.bot_home("Pi") / "bot.json"
        path.write_text(json.dumps({"name": "Pi", "agent": "pi"}), encoding="utf-8")

        result = self.fx.run()

        by_name = {bot.name: bot for bot in result.bots}
        self.assertTrue(by_name["Pi"].stale)
        self.assertIn("no id", by_name["Pi"].stale_reason)

    def test_stale_by_id_wins_even_if_bot_tools_succeeds(self):
        # Orca version skew: bot tools still answers, but bot list omits the
        # id.  The id set difference is authoritative, and a second live bot
        # keeps the list non-empty so this is drift, not exit 2.
        self.fx.bot("Codex", "codex")
        self.fx.orca_result("Codex")
        bot_id = self.fx.bot("Pi", "pi")
        self.fx.orca_result("Pi")
        self.fx.bot_list.pop(bot_id)

        result = self.fx.run()

        by_name = {bot.name: bot for bot in result.bots}
        self.assertTrue(by_name["Pi"].stale)
        self.assertIn(bot_id, by_name["Pi"].stale_reason)
        self.assertEqual(result.errors, [])
        # Pi's own tools result is not consulted once it is stale.
        self.assertFalse(by_name["Pi"].orca_ok)


class OrcaRunnerTest(unittest.TestCase):
    """The real subprocess runner must classify an unknown bot correctly."""

    def _runner(self, script_body: str, tmp: Path):
        script = tmp / "fake-orca"
        script.write_text("#!/bin/sh\n" + script_body, encoding="utf-8")
        script.chmod(0o755)
        return ash.make_subprocess_runner(str(script), 5)

    def test_unknown_bot_json_on_nonzero_exit_raises_unknown_bot(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            runner = self._runner(
                'echo \'{"ok":false,"error":{"code":"invalid_argument",'
                '"message":"No bot named ghost"}}\'\nexit 1\n',
                tmp_path,
            )
            with self.assertRaises(ash.UnknownBotError):
                runner("ghost")

    def test_other_errors_stay_read_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            runner = self._runner(
                'echo \'{"ok":false,"error":{"code":"internal","message":"boom"}}\'\n'
                "exit 1\n",
                tmp_path,
            )
            with self.assertRaises(ash.ReadError) as ctx:
                runner("ghost")
            self.assertNotIsInstance(ctx.exception, ash.UnknownBotError)

    def test_non_json_output_on_nonzero_exit_is_read_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            runner = self._runner("echo 'not json'\nexit 3\n", tmp_path)
            with self.assertRaises(ash.ReadError) as ctx:
                runner("ghost")
            self.assertNotIsInstance(ctx.exception, ash.UnknownBotError)

    def test_success_payload_is_returned(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            runner = self._runner(
                'echo \'{"ok":true,"result":{"own":[],"inherited":[],"problems":{}}}\'\n',
                tmp_path,
            )
            self.assertEqual(runner("Pi"), {"own": [], "inherited": [], "problems": {}})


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
