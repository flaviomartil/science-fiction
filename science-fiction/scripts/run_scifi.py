"""Direct launcher helper for Science Fiction."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "src"))

from science_fiction.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
