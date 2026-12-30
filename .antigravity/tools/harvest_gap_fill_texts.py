#!/usr/bin/env python3
"""
Phase F-4 Gap-Fill Harvester (polite pacing: 2s between Wikimedia requests,
zero 403/CAPTCHA bypassing). Captures remaining key primary legal texts:
- UNDRIP (A/RES/61/295) via Wikisource (paced)
- American Declaration (1948) via Wikisource (paced)
- HBC Royal Charter (1670) via Wikisource (paced)
- ICCPR (1966) via Wikisource (paced)
- Manitoba Act, 1870 via primarydocuments.ca / Wikisource (paced)
- Rupert's Land and North-Western Territory Order (1870) via Wikisource
- Senate Standing Committee Scrip/Secord transcript PDF (sencanada.ca if open)
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import time
from pathlib import Path
import requests

REPO_ROOT = Path(__file__).resolve().parents[2]
LEDGER = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
OUT_MD = REPO_ROOT / "03_Evidentiary_Exhibits" / "GAP_FILL_INTAKE_LOG.md"

HEADERS = {
    "User-Agent": "GRA-LegalArchiveResearch/1.0 (https://github.com/GlobalRestitutionAlliance; archival preservation)",
    "Accept": "text/html,application/json,text/plain,application/pdf,*/*;q=0.8",
}

TARGETS = [
    ("MET-GAP-001", "https://en.wikisource.org/w/index.php?title=United_Nations_Declaration_on_the_Rights_of_Indigenous_Peoples&action=raw", "UNDRIP (A/RES/61/295) Raw Text — Wikisource", "MET-SRC-035", ".txt", 2.0),
    ("MET-GAP-002", "https://en.wikisource.org/w/index.php?title=American_Declaration_of_the_Rights_and_Duties_of_Man&action=raw", "American Declaration of the Rights and Duties of Man (1948) Raw Text", "MET-SRC-036", ".txt", 2.0),
    ("MET-GAP-003", "https://en.wikisource.org/w/index.php?title=Royal_Charter_of_the_Hudson%27s_Bay_Company&action=raw", "Hudson's Bay Company Royal Charter (1670) Raw Text", "MET-VEC-0010", ".txt", 2.0),
    ("MET-GAP-004", "https://en.wikisource.org/w/index.php?title=International_Covenant_on_Civil_and_Political_Rights&action=raw", "ICCPR (1966) Raw Text", "MET-VEC-0216", ".txt", 2.0),
    ("MET-GAP-005", "https://en.wikisource.org/w/index.php?title=Manitoba_Act&action=raw", "Manitoba Act, 1870 (33 Vict., c. 3) Raw Text", "MET-SRC-005", ".txt", 2.0),
    ("MET-GAP-006", "https://en.wikisource.org/w/index.php?title=Rupert%27s_Land_and_North-Western_Territory_Order&action=raw", "Rupert's Land and North-Western Territory Order (1870) Raw Text", "MET-SRC-026", ".txt", 2.0),
    ("MET-GAP-007", "https://en.wikisource.org/w/index.php?title=International_Convention_on_the_Elimination_of_all_Forms_of_Racial_Discrimination&action=raw", "ICERD (1965) Raw Text", "MET-VEC-0216", ".txt", 2.0),
    ("MET-GAP-008", "https://en.wikisource.org/w/index.php?title=Treaty_of_Utrecht_(1713)&action=raw", "Treaty of Utrecht (1713) Raw Text", "MET-VEC-0014", ".txt", 2.0),
    ("MET-GAP-009", "https://en.wikisource.org/w/index.php?title=Royal_Proclamation_of_1763&action=raw", "Royal Proclamation of 1763 Raw Text", "MET-VEC-0021", ".txt", 2.0),
    ("MET-GAP-010", "https://en.wikisource.org/w/index.php?title=Canadian_Pacific_Railway_Act&action=raw", "Canadian Pacific Railway Act (1881) Probe", "MET-VEC-0083", ".txt", 2.0),
    ("MET-GAP-011", "https://primarydocuments.ca/manitoba-act-1870/", "Manitoba Act 1870 — PrimaryDocuments.ca", "MET-SRC-005", ".html", 1.0),
    ("MET-GAP-012", "https://primarydocuments.ca/constitution-act-1982/", "Constitution Act 1982 — PrimaryDocuments.ca", "MET-SRC-006", ".html", 1.0),
    ("MET-GAP-013", "https://primarydocuments.ca/ruperts-land-and-north-western-territory-order-1870/", "Rupert's Land Order 1870 — PrimaryDocuments.ca", "MET-SRC-026", ".html", 1.0),
    ("MET-GAP-014", "https://primarydocuments.ca/the-indian-act-1876/", "Indian Act 1876 (39 Vict., c. 18) — PrimaryDocuments.ca", "MET-SRC-012", ".html", 1.0),
    ("MET-GAP-015", "https://primarydocuments.ca/dominion-lands-act-1872/", "Dominion Lands Act 1872 — PrimaryDocuments.ca", "MET-VEC-0062", ".html", 1.0),
    ("MET-GAP-016", "https://sencanada.ca/en/content/sen/committee/432/APPA/55436-e", "Senate APPA Proceeding (Metis Scrip / Secord context probe)", "MET-VEC-0131", ".html", 1.0),
    ("MET-GAP-017", "https://digitalcommons.osgoode.yorku.ca/cgi/viewcontent.cgi?article=1277&context=ohlj", "Osgoode Hall Law Journal Probe (Scrip / Aboriginal Law)", "MET-VEC-0133", ".pdf", 1.0),
]


def main() -> int:
    LEDGER.mkdir(parents=True, exist_ok=True)
    sess = requests.Session()
    sess.headers.update(HEADERS)
    rows = []
    ok = 0
    fail = 0
    for gid, url, title, maps_to, ext, delay in TARGETS:
        time.sleep(delay)
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        try:
            r = sess.get(url, timeout=20, allow_redirects=True)
            data = r.content
            if r.status_code == 200 and len(data) > 400 and b"This page does not exist" not in data[:1200]:
                sha = hashlib.sha256(data).hexdigest()
                fname = f"{gid}_{title.lower()[:38].replace(' ', '_').replace('/', '_').replace('(', '').replace(')', '').replace(',', '').replace('.', '').replace('-', '_').replace('—', '_').replace(':', '').replace(chr(39), '')}{ext}"
                fname = "__".join(p for p in fname.split("__") if p)
                # Ensure clean filename
                import re
                safe = re.sub(r"[^a-zA-Z0-9_.]", "_", fname)
                safe = re.sub(r"_+", "_", safe)
                (LEDGER / safe).write_bytes(data)
                meta = {
                    "source_id": gid, "maps_to": maps_to, "title": title,
                    "requested_url": url, "final_url": r.url, "http_status": r.status_code,
                    "content_type": r.headers.get("Content-Type", ""), "bytes": len(data),
                    "sha256": sha, "captured_at": now,
                    "verification_status": "PUBLIC_CAPTURE_UNAUTHENTICATED",
                    "artifact_filename": safe,
                }
                (LEDGER / f"{safe}.meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8", newline="\n")
                ok += 1
                rows.append((gid, maps_to, "PUBLIC_CAPTURE_UNAUTHENTICATED", r.status_code, len(data), sha[:16], safe, title))
                print(f"[OK]   {gid} ({len(data):>7} B) {sha[:12]} -> {safe}")
            else:
                fail += 1
                rows.append((gid, maps_to, "CAPTURE_FAILED", r.status_code, len(data), "—", f"HTTP {r.status_code}, {len(data)} B", title))
                print(f"[FAIL] {gid} HTTP {r.status_code}, {len(data)} B | {title}")
        except Exception as exc:
            fail += 1
            rows.append((gid, maps_to, "CAPTURE_FAILED", "ERR", 0, "—", str(exc)[:80], title))
            print(f"[ERR]  {gid} {exc}")

    md = [
        "# GAP-FILL OPEN-TEXT INTAKE LOG (Phase F-4)",
        "",
        f"**Updated:** {dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | **Captured:** {ok} / {len(TARGETS)} | **Failed:** {fail}",
        "",
        "| ID | Maps To | Status | HTTP | Bytes | SHA-256 (16) | Artifact / Error | Title |",
        "| :--- | :--- | :--- | :---: | ---: | :--- | :--- | :--- |",
    ]
    for gid, mto, st, hst, nb, sha, art, title in rows:
        md.append(f"| `{gid}` | `{mto}` | `{st}` | {hst} | {nb:,} | `{sha}` | `{art}` | {title} |")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(f"SUMMARY GAP: ok={ok} fail={fail} total={len(TARGETS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
