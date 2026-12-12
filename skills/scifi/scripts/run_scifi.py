"""Helper script to run Science Fiction demo or JSON-LD export from any skill folder."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))

from science_fiction.engine import run_full_demo
from science_fiction.storage import to_jsonld


def main() -> int:
    bundle = run_full_demo(seed=2026)
    print(json.dumps(to_jsonld(bundle), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
