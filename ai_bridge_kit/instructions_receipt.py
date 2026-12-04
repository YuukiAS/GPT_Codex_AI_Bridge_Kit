from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path
from typing import Any


SCHEMA_VERSION = 1
ISSUER = "ai-bridge-kit/instructions-receipt-v1"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
SAFE_ID = re.compile(r"^[A-Za-z0-9._-]+$")


class ReceiptError(RuntimeError):
    pass


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_object(path: Path, label: str) -> dict[str, Any]:
    if path.is_symlink() or not path.is_file():
        raise ReceiptError(f"{label} must be a regular non-symlink file")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ReceiptError(f"{label} must be valid UTF-8 JSON") from exc
    if not isinstance(value, dict):
        raise ReceiptError(f"{label} must be a JSON object")
    return value


def require_string(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ReceiptError(f"{field} must be a non-empty string")
    return value


def atomic_write(path: Path, data: bytes, mode: int = 0o444) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink() or path.exists():
        raise ReceiptError(f"refusing to replace existing receipt output: {path}")
    descriptor, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, mode)
        os.replace(temporary, path)
        directory = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if temporary.exists():
            temporary.unlink()


def write_receipt(event_path: Path, instructions_path: Path, output_root: Path) -> dict[str, Any]:
    event = read_object(event_path, "host event")
    if event.get("schema_version") != SCHEMA_VERSION or event.get("record_type") != "codex-instructions-load":
        raise ReceiptError("host event type/schema is not accepted")
    if instructions_path.is_symlink() or not instructions_path.is_file():
        raise ReceiptError("instructions content must be a regular non-symlink file")
    if output_root.is_symlink() or output_root.exists():
        raise ReceiptError("output root must be a new non-symlink directory")

    exact_fields = (
        "target",
        "target_path",
        "entrypoint",
        "session_id",
        "session_started_at",
        "observed_at",
        "manifest_sha256",
    )
    for field in exact_fields:
        require_string(event.get(field), field)
    session_id = str(event["session_id"])
    if not SAFE_ID.fullmatch(session_id):
        raise ReceiptError("session_id contains unsafe path characters")
    if not HEX64.fullmatch(str(event["manifest_sha256"])):
        raise ReceiptError("manifest_sha256 must be 64 lowercase hex characters")

    content = instructions_path.read_bytes()
    loaded_sha = digest(content)
    content_relative = f"instructions/{session_id}.txt"
    host_record = {
        "schema_version": SCHEMA_VERSION,
        "record_type": "codex-instructions-load",
        **{field: event[field] for field in exact_fields},
        "loaded_instructions_sha256": loaded_sha,
        "instructions_content_file": content_relative,
    }
    host_bytes = (json.dumps(host_record, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    receipt = {
        "schema_version": SCHEMA_VERSION,
        "issuer": ISSUER,
        **{field: event[field] for field in exact_fields},
        "loaded_instructions_sha256": loaded_sha,
        "host_record_sha256": digest(host_bytes),
    }
    receipt_bytes = (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    output_root.mkdir(parents=True, mode=0o755)
    try:
        atomic_write(output_root / content_relative, content)
        atomic_write(output_root / "host-record.json", host_bytes)
        atomic_write(output_root / "receipt.json", receipt_bytes)
        os.chmod(output_root / "instructions", 0o555)
        os.chmod(output_root, 0o555)
    except BaseException:
        if output_root.exists():
            os.chmod(output_root, 0o755)
        raise
    return {
        "status": "RECEIPT_WRITTEN",
        "issuer": ISSUER,
        "target": event["target"],
        "session_id": session_id,
        "loaded_instructions_sha256": loaded_sha,
        "output_root": str(output_root),
        "receipt": str(output_root / "receipt.json"),
        "host_record": str(output_root / "host-record.json"),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-bridge instructions-receipt",
        description="Write a host-bound fresh-thread instructions receipt from an external host observation.",
    )
    parser.add_argument("--event", type=Path, required=True)
    parser.add_argument("--instructions-content", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = write_receipt(args.event, args.instructions_content, args.output_root)
    except (OSError, ReceiptError) as exc:
        print(json.dumps({"status": "RECEIPT_ERROR", "error": str(exc)}, ensure_ascii=False), file=os.sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
