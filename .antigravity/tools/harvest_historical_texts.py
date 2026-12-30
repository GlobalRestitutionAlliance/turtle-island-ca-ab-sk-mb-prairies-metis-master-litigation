#!/usr/bin/env python3
"""
Phase F-3 Full-Text Primary Historical Book, Trial & Diary Harvester
Fetches public-domain OCR full-text (_djvu.txt) editions from Internet Archive
for key verified 1819-1914 Prairie Metis primary sources discovered via MET-ALT-027/029,
saves raw bytes + FIPS 180-4 SHA-256 .meta.json sidecars in Immutable_Ledger/.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import requests

REPO_ROOT = Path(__file__).resolve().parents[2]
LEDGER = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
OUT_MD = REPO_ROOT / "03_Evidentiary_Exhibits" / "HISTORICAL_TEXTS_INTAKE_LOG.md"

HEADERS = {"User-Agent": "GRA-Public-Domain-Archive-Harvester/1.0"}
ITEMS = [
    ("MET-TXT-001", "queenvslouisriel00riel_1", "1886", "The Queen vs. Louis Riel — Regina High Treason Trial Transcript", "MET-VEC-0097"),
    ("MET-TXT-002", "cihm_30387", "1880", "Alexander Morris — The Treaties of Canada (MB & NWT, inc. Treaty 3 Half-Breed Adhesion)", "MET-VEC-0061"),
    ("MET-TXT-003", "cihm_50982", "1886", "Dept. of Militia & Defence — Report upon the Suppression of the Rebellion in the NWT", "MET-VEC-0002"),
    ("MET-TXT-004", "cihm_18595", "1819", "UK Colonial Office — Papers Relating to the Red River Settlement (Seven Oaks / Coltman)", "MET-VEC-0032"),
    ("MET-TXT-005", "redriversettlem00rossgoog", "1856", "Alexander Ross — The Red River Settlement (eyewitness Sayer Trial account)", "MET-VEC-0038"),
    ("MET-TXT-006", "hudsonsbaycompan00mart", "1898", "Archer Martin — HBC Land Tenures and the Occupation of Assiniboia", "MET-VEC-0036"),
    ("MET-TXT-007", "canadiannorthwes01olivuoft", "1914", "E.H. Oliver — The Canadian North-West: Minutes of Councils of Assiniboia (Vol. 1)", "MET-VEC-0037"),
    ("MET-TXT-008", "redriversettleme00publiala", "1910", "Public Archives of Canada — Red River Settlement Papers", "MET-VEC-0030"),
    ("MET-TXT-009", "earlydaysatredri00adamrich", "1894", "Ann Adams — Early Days at Red River Settlement, 1821-1829 (first-hand reminiscence)", "MET-VEC-0034"),
    ("MET-TXT-010", "P001470", "1887", "Lt.-Col. W.H. Jackson — 1885 Rebellion Supply, Pay & Transport Report", "MET-VEC-0092"),
    ("MET-TXT-011", "cihm_39318", "1874", "US Dept. of the Interior — Half-Breed Scrip, Chippewas of Lake Superior (comparative)", "MET-VEC-0003"),
    ("MET-TXT-012", "lordselkirkswork00martrich", "1916", "Chester Martin — Lord Selkirk's Work in Canada", "MET-VEC-0030"),
]


def main() -> int:
    LEDGER.mkdir(parents=True, exist_ok=True)
    sess = requests.Session()
    sess.headers.update(HEADERS)
    rows = []
    ok = 0
    fail = 0
    for tid, ident, yr, title, vec in ITEMS:
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        # Query metadata to discover exact _djvu.txt filename
        try:
            mr = sess.get(f"https://archive.org/metadata/{ident}/files", timeout=20)
            if mr.status_code != 200:
                raise RuntimeError(f"metadata HTTP {mr.status_code}")
            files = mr.json().get("result", [])
            txt_file = next((f["name"] for f in files if f.get("name", "").endswith("_djvu.txt")), None)
            if not txt_file:
                txt_file = next((f["name"] for f in files if f.get("name", "").endswith(".txt")), None)
            if not txt_file:
                raise RuntimeError("no .txt OCR artifact available")
            dl_url = f"https://archive.org/download/{ident}/{txt_file}"
            dr = sess.get(dl_url, timeout=45, stream=True)
            if dr.status_code != 200:
                raise RuntimeError(f"download HTTP {dr.status_code}")
            buf = bytearray()
            truncated = False
            cap = 4 * 1024 * 1024  # 4 MB cap per OCR text
            for ch in dr.iter_content(65536):
                if not ch:
                    continue
                if len(buf) + len(ch) > cap:
                    buf.extend(ch[: cap - len(buf)])
                    truncated = True
                    break
                buf.extend(ch)
            data = bytes(buf)
            sha = hashlib.sha256(data).hexdigest()
            fname = f"{tid}_{ident}_ocr.txt"
            (LEDGER / fname).write_bytes(data)
            meta = {
                "source_id": tid,
                "ia_identifier": ident,
                "year": yr,
                "title": title,
                "linked_vector": vec,
                "requested_url": dl_url,
                "final_url": dr.url,
                "http_status": dr.status_code,
                "bytes": len(data),
                "truncated_at_cap": truncated,
                "sha256": sha,
                "captured_at": now,
                "verification_status": "PUBLIC_CAPTURE_UNAUTHENTICATED",
                "artifact_filename": fname,
            }
            (LEDGER / f"{fname}.meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8", newline="\n")
            ok += 1
            rows.append((tid, ident, yr, vec, "PUBLIC_CAPTURE_UNAUTHENTICATED", len(data), sha[:16], fname, title))
            print(f"[OK]   {tid} ({len(data):>8} B{' TRUNC' if truncated else ''}) {sha[:12]} -> {fname}")
        except Exception as exc:
            fail += 1
            rows.append((tid, ident, yr, vec, "CAPTURE_FAILED", 0, "—", str(exc)[:80], title))
            print(f"[FAIL] {tid} {ident}: {exc}")

    md = [
        "# HISTORICAL FULL-TEXT PRIMARY ARCHIVE LOG (Phase F-3 — Internet Archive OCR Texts)",
        "",
        f"**Updated:** {dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}  ",
        f"**Captured:** {ok} / {len(ITEMS)} (`PUBLIC_CAPTURE_UNAUTHENTICATED` — OCR text subject to verification against scanned microfilm/PDF originals)",
        "",
        "| ID | Year | IA Identifier | Vector | Bytes | SHA-256 (16) | Artifact / Error | Title |",
        "| :--- | :---: | :--- | :--- | ---: | :--- | :--- | :--- |",
    ]
    for tid, ident, yr, vec, st, nb, sha, art, title in rows:
        md.append(f"| `{tid}` | {yr} | `{ident}` | `{vec}` | {nb:,} | `{sha}` | `{art}` | {title} |")
    OUT_MD.write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(f"SUMMARY TXT: ok={ok} fail={fail} total={len(ITEMS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
