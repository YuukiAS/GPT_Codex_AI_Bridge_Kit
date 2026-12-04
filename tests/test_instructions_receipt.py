from __future__ import annotations

import hashlib
import json
import os
import stat
import tempfile
import unittest
from pathlib import Path

from ai_bridge_kit import bridge_cli


class InstructionsReceiptTests(unittest.TestCase):
    def test_host_event_writes_bound_read_only_receipt(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            event = {
                "schema_version": 1,
                "record_type": "codex-instructions-load",
                "target": "windows",
                "target_path": "/fixture/targets/windows/AGENTS.md",
                "entrypoint": "fixture-fresh-thread",
                "session_id": "session-new",
                "session_started_at": "2026-12-04T00:00:02+00:00",
                "observed_at": "2026-12-04T00:00:03+00:00",
                "manifest_sha256": "c" * 64,
            }
            event_path = root / "event.json"
            event_path.write_text(json.dumps(event), encoding="utf-8")
            content = root / "loaded.txt"
            content.write_text("fixture candidate instructions\n", encoding="utf-8")
            output = root / "trusted"

            exit_code = bridge_cli.main(
                [
                    "instructions-receipt",
                    "--event", str(event_path),
                    "--instructions-content", str(content),
                    "--output-root", str(output),
                ]
            )
            self.assertEqual(exit_code, 0)
            host_bytes = (output / "host-record.json").read_bytes()
            host = json.loads(host_bytes)
            receipt = json.loads((output / "receipt.json").read_text(encoding="utf-8"))
            expected_sha = hashlib.sha256(content.read_bytes()).hexdigest()
            self.assertEqual(host["loaded_instructions_sha256"], expected_sha)
            self.assertEqual(receipt["loaded_instructions_sha256"], expected_sha)
            self.assertEqual(receipt["host_record_sha256"], hashlib.sha256(host_bytes).hexdigest())
            self.assertEqual(receipt["issuer"], "ai-bridge-kit/instructions-receipt-v1")
            self.assertFalse(stat.S_IMODE(output.stat().st_mode) & 0o222)
            self.assertFalse(stat.S_IMODE((output / "receipt.json").stat().st_mode) & 0o222)
            os.chmod(output, 0o755)
            os.chmod(output / "instructions", 0o755)

    def test_writer_refuses_to_replace_existing_output_root(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            event_path = root / "event.json"
            event_path.write_text("{}", encoding="utf-8")
            content = root / "loaded.txt"
            content.write_text("x", encoding="utf-8")
            output = root / "trusted"
            output.mkdir()
            exit_code = bridge_cli.main(
                [
                    "instructions-receipt",
                    "--event", str(event_path),
                    "--instructions-content", str(content),
                    "--output-root", str(output),
                ]
            )
            self.assertEqual(exit_code, 2)


if __name__ == "__main__":
    unittest.main()
