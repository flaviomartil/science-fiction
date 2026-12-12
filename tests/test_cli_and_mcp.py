"""Unit tests for CLI subcommands, formatters, and MCP 2026 JSON-RPC server."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from science_fiction.cli import main as cli_main
from science_fiction.mcp_server import MCP_PROTOCOL_VERSION, handle_jsonrpc_message


class TestCLIAndMCP(unittest.TestCase):
    def test_cli_doctor_and_demo_html(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = cli_main(["--no-color", "doctor"])
        self.assertEqual(rc, 0)
        self.assertIn("stdlib-only core: PASS", buf.getvalue())

        with tempfile.TemporaryDirectory() as tmp:
            # Test dry-run demo
            buf2 = io.StringIO()
            with redirect_stdout(buf2):
                rc2 = cli_main(["--dry-run", "--no-color", "demo"])
            self.assertEqual(rc2, 0)
            self.assertIn("NULL / NEGATIVE FINDING", buf2.getvalue())

            # Test jsonld output
            buf3 = io.StringIO()
            with redirect_stdout(buf3):
                rc3 = cli_main(["--format", "jsonld", "demo"])
            self.assertEqual(rc3, 0)
            parsed = json.loads(buf3.getvalue())
            self.assertEqual(parsed["@type"], "scifi:PreregisteredDossier")

    def test_cli_install_host(self) -> None:
        for host in ("claude", "antigravity", "codex"):
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = cli_main(["install-host", host])
            self.assertEqual(rc, 0)
            self.assertTrue(len(buf.getvalue()) > 10)

    def test_mcp_initialize_and_tools_call(self) -> None:
        init_resp = handle_jsonrpc_message({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        assert init_resp is not None
        self.assertEqual(init_resp["result"]["protocolVersion"], MCP_PROTOCOL_VERSION)

        list_resp = handle_jsonrpc_message({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        assert list_resp is not None
        names = [t["name"] for t in list_resp["result"]["tools"]]
        self.assertIn("scifi_design", names)
        self.assertIn("scifi_demo", names)

        call_resp = handle_jsonrpc_message(
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "scifi_design", "arguments": {}}}
        )
        assert call_resp is not None
        self.assertFalse(call_resp["result"]["isError"])
        payload = json.loads(call_resp["result"]["content"][0]["text"])
        self.assertTrue(payload["design"]["adjustment"]["identifiable"])


if __name__ == "__main__":
    unittest.main()
