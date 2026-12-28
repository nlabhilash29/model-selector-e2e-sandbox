"""Offline tests for the synthetic Acme ITSM sample agent.

These tests mock provider SDKs. They need no API keys and make no network calls.
They check that each step still runs after a model id changes.
"""

from __future__ import annotations

import importlib
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from tests.fakes import CANNED, install_fake_sdks


def _create_mock(module: object, *attrs: str):
    current = module
    for attr in attrs:
        current = getattr(current, attr)
    return current

ROOT = Path(__file__).resolve().parents[1]
AGENT_MODULES = (
    "gateway_classify",
    "policy_check",
    "playbook_rank",
    "handover_summary",
    "root_cause",
)
KEY_ENV_VARS = (
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "OPENROUTER_API_KEY",
    "LITELLM_API_KEY",
)


def _reload_agent_modules() -> dict[str, object]:
    loaded = {}
    for name in AGENT_MODULES:
        sys.modules.pop(name, None)
        loaded[name] = importlib.import_module(name)
    return loaded


class SampleAgentOfflineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        cls._saved_env = {name: os.environ.pop(name, None) for name in KEY_ENV_VARS}
        install_fake_sdks()
        cls.modules = _reload_agent_modules()

    @classmethod
    def tearDownClass(cls) -> None:
        for name, value in cls._saved_env.items():
            if value is None:
                os.environ.pop(name, None)
            else:
                os.environ[name] = value

    def test_no_provider_keys_are_required(self) -> None:
        for name in KEY_ENV_VARS:
            self.assertFalse(os.environ.get(name))

    def test_gateway_classify_returns_model_text(self) -> None:
        module = self.modules["gateway_classify"]
        result = module.classify_request("I need admin access to Figma")
        self.assertEqual(result, CANNED)
        create = _create_mock(module, "client", "chat", "completions", "create")
        create.assert_called()
        kwargs = create.call_args.kwargs
        self.assertTrue(kwargs.get("model"))
        self.assertIn("I need admin access to Figma", str(kwargs.get("messages")))

    def test_policy_check_returns_model_text(self) -> None:
        module = self.modules["policy_check"]
        result = module.is_allowed("Design employee asks for Figma admin")
        self.assertEqual(result, CANNED)
        create = _create_mock(module, "client", "messages", "create")
        create.assert_called()
        kwargs = create.call_args.kwargs
        self.assertTrue(kwargs.get("model"))
        self.assertIn("Design employee asks for Figma admin", str(kwargs.get("messages")))

    def test_playbook_rank_returns_model_text(self) -> None:
        module = self.modules["playbook_rank"]
        result = module.rank_playbooks(
            "How do I get Figma admin access?",
            ["Figma access guide", "Figma licence FAQ", "Okta group guide"],
        )
        self.assertEqual(result, CANNED)
        create = module.litellm.completion
        create.assert_called()
        kwargs = create.call_args.kwargs
        self.assertTrue(kwargs.get("model"))
        self.assertIn("How do I get Figma admin access?", str(kwargs.get("messages")))

    def test_handover_summary_returns_model_text(self) -> None:
        module = self.modules["handover_summary"]
        result = module.write_handover("Jordan Hale, Figma admin grant failed")
        self.assertEqual(result, CANNED)
        invoke = getattr(module.llm, "invoke")
        invoke.assert_called()
        prompt = invoke.call_args.args[0]
        self.assertIn("Jordan Hale, Figma admin grant failed", prompt)
        self.assertTrue(module.llm.model)

    def test_root_cause_returns_model_text(self) -> None:
        module = self.modules["root_cause"]
        result = module.diagnose("Device disk cache is full. App health degraded.")
        self.assertEqual(result, CANNED)
        create = _create_mock(module, "client", "chat", "completions", "create")
        create.assert_called()
        kwargs = create.call_args.kwargs
        self.assertTrue(kwargs.get("model"))
        self.assertIn("Device disk cache is full", str(kwargs.get("messages")))

    def test_anchor_extraction_runs_offline_with_mocked_fetch(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node is required to exercise anchor_extraction.ts")
        harness = ROOT / "tests" / "run_anchor_extraction.mjs"
        completed = subprocess.run(
            [node, "--experimental-strip-types", str(harness)],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(
            completed.returncode,
            0,
            msg=completed.stdout + completed.stderr,
        )
        self.assertIn("Riley Chen", completed.stdout)


if __name__ == "__main__":
    unittest.main()
