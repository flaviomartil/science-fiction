"""Security policy, read-only guardrails, path containment, and digest-bound ActionIntent."""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


class PolicyViolationError(PermissionError):
    """Raised when an operation violates read-only mode or path containment."""


@dataclass(frozen=True)
class ActionIntent:
    action: str
    target_path: str
    payload_sha256: str
    dry_run: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def compute_payload_digest(payload: Any) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def ensure_contained_path(candidate: str | Path, workspace_root: str | Path) -> Path:
    """Resolve candidate path and ensure it stays inside workspace_root."""
    root = Path(workspace_root).resolve()
    target = Path(candidate).resolve()
    try:
        target.relative_to(root)
    except ValueError as exc:
        raise PolicyViolationError(
            f"Path '{target}' escapes workspace root '{root}'. Refusing to touch anything outside."
        ) from exc
    return target


def verify_action_intent(
    intent: ActionIntent,
    payload: Any,
    *,
    allow_write: bool,
    workspace_root: str | Path,
) -> Path:
    """Validate that an ActionIntent is authorized, digest-bound, and path-contained."""
    if not allow_write and not intent.dry_run:
        raise PolicyViolationError(
            f"Read-only policy blocks '{intent.action}'. Pass --dry-run to preview or explicitly authorize writes."
        )
    expected = compute_payload_digest(payload)
    if intent.payload_sha256 != expected:
        raise PolicyViolationError(
            f"ActionIntent digest mismatch for '{intent.action}': expected {expected[:12]}..., got {intent.payload_sha256[:12]}..."
        )
    return ensure_contained_path(intent.target_path, workspace_root)
