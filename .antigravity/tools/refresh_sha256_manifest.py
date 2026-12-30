#!/usr/bin/env python3
"""
Regenerate VERIFICATION_KEYS/sha256_manifest.txt (FIPS 180-4 SHA-256, Unix LF,
forward-slash relative paths compatible with `sha256sum -c --strict`).
Skips .git/, VERIFICATION_KEYS/sha256_manifest.txt itself, and __pycache__/.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST = REPO_ROOT / "VERIFICATION_KEYS" / "sha256_manifest.txt"


def main() -> int:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    entries = []
    for p in sorted(REPO_ROOT.rglob("*"), key=lambda x: x.relative_to(REPO_ROOT).as_posix()):
        if not p.is_file():
            continue
        rel = p.relative_to(REPO_ROOT).as_posix()
        if rel.startswith(".git/") or "__pycache__/" in rel or rel == "VERIFICATION_KEYS/sha256_manifest.txt":
            continue
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        entries.append(f"{digest}  {rel}")
    MANIFEST.write_text("\n".join(entries) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {len(entries)} SHA-256 entries to {MANIFEST.relative_to(REPO_ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
