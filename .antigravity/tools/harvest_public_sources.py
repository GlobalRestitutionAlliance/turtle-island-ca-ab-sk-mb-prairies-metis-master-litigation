#!/usr/bin/env python3
"""
Phase F Public Primary Source Harvester — Prairie Metis Master Litigation
Downloads authoritative public legal/archival sources listed in
03_Evidentiary_Exhibits/PRIMARY_PUBLIC_SOURCES.csv into Immutable_Ledger/,
computes FIPS 180-4 SHA-256 checksums, writes .meta.json provenance sidecars,
and emits EVIDENCE_INTAKE_LOG.md.

Doctrine:
- Every capture defaults to PUBLIC_CAPTURE_UNAUTHENTICATED (never VERIFIED).
- Failures (403, timeout, TLS, DNS) are logged transparently as CAPTURE_FAILED.
- Strict Unix LF output; zero fabrication.
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import mimetypes
import os
import re
import sys
from pathlib import Path

import requests

REPO_ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = REPO_ROOT / "03_Evidentiary_Exhibits" / "PRIMARY_PUBLIC_SOURCES.csv"
LEDGER_DIR = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
INTAKE_LOG = REPO_ROOT / "03_Evidentiary_Exhibits" / "EVIDENCE_INTAKE_LOG.md"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36 GRA-Public-Archive-Harvester/1.0"
    ),
    "Accept": "text/html,application/xhtml+xml,application/pdf,*/*;q=0.8",
    "Accept-Language": "en-CA,en;q=0.9,fr-CA;q=0.8",
}

MAX_BYTES = 12 * 1024 * 1024  # 12 MB safety cap per capture


def slugify(text: str, max_len: int = 48) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", text).strip("_").lower()
    return s[:max_len].strip("_") or "source"


def pick_ext(url: str, content_type: str) -> str:
    ct = (content_type or "").split(";")[0].strip().lower()
    if ct == "application/pdf" or url.lower().endswith(".pdf"):
        return ".pdf"
    if "html" in ct:
        return ".html"
    if "json" in ct:
        return ".json"
    if "xml" in ct:
        return ".xml"
    if "plain" in ct:
        return ".txt"
    guessed = mimetypes.guess_extension(ct) if ct else None
    return guessed or ".bin"


def main() -> int:
    LEDGER_DIR.mkdir(parents=True, exist_ok=True)
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    session = requests.Session()
    session.headers.update(HEADERS)

    results = []
    ok_count = 0
    fail_count = 0

    for row in rows:
        sid = row["source_id"].strip()
        url = row["url"].strip()
        title = row["title"].strip()
        now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

        if not url:
            row["status"] = "SKIPPED_NO_URL"
            results.append((sid, title, url, "SKIPPED_NO_URL", None, 0, None, "No URL"))
            continue

        try:
            resp = session.get(url, timeout=20, allow_redirects=True, stream=True)
            http_status = resp.status_code
            ct = resp.headers.get("Content-Type", "")
            chunks = []
            total = 0
            truncated = False
            for chunk in resp.iter_content(chunk_size=65536):
                if not chunk:
                    continue
                if total + len(chunk) > MAX_BYTES:
                    chunks.append(chunk[: MAX_BYTES - total])
                    total = MAX_BYTES
                    truncated = True
                    break
                chunks.append(chunk)
                total += len(chunk)
            body = b"".join(chunks)

            if http_status == 200 and total > 256:
                ext = pick_ext(resp.url, ct)
                fname = f"{sid}_{slugify(title)}{ext}"
                fpath = LEDGER_DIR / fname
                # Normalize HTML/text? NO — preserve exact raw bytes for forensic SHA-256 fidelity!
                fpath.write_bytes(body)
                sha256 = hashlib.sha256(body).hexdigest()

                meta = {
                    "source_id": sid,
                    "title": title,
                    "portal_name": row.get("portal_name", ""),
                    "source_family": row.get("source_family", ""),
                    "era": row.get("era", ""),
                    "requested_url": url,
                    "final_url": resp.url,
                    "http_status": http_status,
                    "content_type": ct,
                    "bytes": total,
                    "truncated_at_cap": truncated,
                    "sha256": sha256,
                    "captured_at": now_iso,
                    "custodian": "GlobalRestitutionAlliance automated Phase F public-source harvester",
                    "verification_status": "PUBLIC_CAPTURE_UNAUTHENTICATED",
                    "artifact_filename": fname,
                    "response_headers": {
                        k: v
                        for k, v in resp.headers.items()
                        if k.lower()
                        in {
                            "date",
                            "server",
                            "content-type",
                            "content-length",
                            "last-modified",
                            "etag",
                            "cache-control",
                        }
                    },
                }
                meta_path = LEDGER_DIR / f"{fname}.meta.json"
                meta_path.write_text(
                    json.dumps(meta, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
                row["status"] = "PUBLIC_CAPTURE_UNAUTHENTICATED"
                ok_count += 1
                results.append(
                    (sid, title, url, "PUBLIC_CAPTURE_UNAUTHENTICATED", http_status, total, sha256, fname)
                )
                print(f"[OK] {sid} ({http_status}, {total} B) {sha256[:12]} -> {fname}")
            else:
                reason = f"HTTP {http_status}, {total} bytes"
                row["status"] = "CAPTURE_FAILED"
                fail_count += 1
                results.append((sid, title, url, "CAPTURE_FAILED", http_status, total, None, reason))
                meta_path = LEDGER_DIR / f"{sid}_FAILED.meta.json"
                meta_path.write_text(
                    json.dumps(
                        {
                            "source_id": sid,
                            "title": title,
                            "requested_url": url,
                            "final_url": resp.url,
                            "http_status": http_status,
                            "bytes": total,
                            "captured_at": now_iso,
                            "verification_status": "CAPTURE_FAILED",
                            "reason": reason,
                        },
                        indent=2,
                        ensure_ascii=False,
                    )
                    + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
                print(f"[FAIL] {sid} {reason} ({url})")
        except Exception as exc:
            reason = f"{type(exc).__name__}: {str(exc)[:180]}"
            row["status"] = "CAPTURE_FAILED"
            fail_count += 1
            results.append((sid, title, url, "CAPTURE_FAILED", None, 0, None, reason))
            print(f"[ERR] {sid} {reason} ({url})")

    # Write updated CSV statuses (LF line endings)
    fieldnames = list(rows[0].keys()) if rows else []
    with CSV_PATH.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    # Emit EVIDENCE_INTAKE_LOG.md
    ts = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# EVIDENCE INTAKE LOG — Métis Nation — Canada (Prairies)",
        "",
        f"**Updated:** {ts}  ",
        f"**Total Seeded Sources:** {len(rows)} | **Captured (`PUBLIC_CAPTURE_UNAUTHENTICATED`):** {ok_count} | **Failed (`CAPTURE_FAILED`):** {fail_count}  ",
        "**Custodian:** GlobalRestitutionAlliance — Phase F Automated Public-Source Harvest  ",
        "**Authentication Rule:** No captured web artifact may be promoted to `VERIFIED` or `AUTHENTICATED` without human custodial authentication and qualified counsel review (Phase H).",
        "",
        "| Source ID | Status | HTTP | Bytes | SHA-256 (first 16) | Artifact / Failure Reason | Title |",
        "| :--- | :--- | :---: | ---: | :--- | :--- | :--- |",
    ]
    for sid, title, url, status, http_st, nbytes, sha, detail in results:
        sha_s = f"`{sha[:16]}...`" if sha else "—"
        http_s = str(http_st) if http_st is not None else "ERR"
        safe_title = title.replace("|", "\\|")
        safe_detail = str(detail).replace("|", "\\|")
        lines.append(
            f"| `{sid}` | `{status}` | {http_s} | {nbytes:,} | {sha_s} | `{safe_detail}` | {safe_title} |"
        )
    lines.extend(
        [
            "",
            "## Follow-Up Worklist",
            "- Any `CAPTURE_FAILED` source (e.g. HTTP 403/429 bot protection, timeout, or redirect wall) remains an open Phase F lead for manual or archival-portal acquisition.",
            "- Raw binary/HTML bytes in `Immutable_Ledger/` are hashed as received; sidecar `.meta.json` files record full HTTP provenance.",
            "",
        ]
    )
    INTAKE_LOG.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"\nSUMMARY: ok={ok_count} fail={fail_count} total={len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
