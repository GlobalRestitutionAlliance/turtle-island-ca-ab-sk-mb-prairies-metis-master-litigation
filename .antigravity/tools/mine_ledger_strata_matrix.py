#!/usr/bin/env python3
"""
Local Full-Ledger Strata, Co-Occurrence & Asymmetry Miner ($0 Cloud Compute)
Scans ALL locally hashed artifacts inside 03_Evidentiary_Exhibits/Immutable_Ledger/
(PDF via PyMuPDF, HTML, TXT, JSON) and produces strictly deterministic,
zero-fabrication analytical matrices inside 00_Master_Knowledge_Base/:

  1. CC39_Briefs_Asymmetry_Matrix.{csv,md}
  2. Primary_Text_Actor_Cooccurrence_Web.{csv,md}
  3. Extracted_Quantities_and_Instruments_Index.csv
  4. Captured_Primary_Evidence_Digest.md (refreshed v3 header + full live-ledger stats)

Doctrine: Research & data-gathering only. Zero VERIFIED assertions.
All extracted values carry EXTRACTED_RAW_PENDING_COUNSEL_REVIEW / PUBLIC_CAPTURE_UNAUTHENTICATED.
Strict Unix LF output.
"""
from __future__ import annotations

import collections
import csv
import hashlib
import json
import re
from pathlib import Path

import pymupdf

REPO_ROOT = Path(__file__).resolve().parents[2]
LEDGER = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
KB_DIR = REPO_ROOT / "00_Master_Knowledge_Base"

ACTORS_AND_MECHANISMS: list[tuple[str, str]] = [
    ("Hudson's Bay Company / HBC", r"Hudson['’]?s\s+Bay|\bH\.?B\.?C\.?\b"),
    ("North West Company / NWC", r"North\s*West\s+Company|\bN\.?W\.?C\.?\b"),
    ("Bank of Montreal / BMO", r"Bank\s+of\s+Montreal"),
    ("Canadian Pacific / CPR / CPKC", r"Canadian\s+Pacific|\bC\.?P\.?R\.?\b|\bCPKC\b"),
    ("Donald A. Smith / Strathcona", r"Donald\s+(?:A\.\s*)?Smith|Strathcona"),
    ("George Stephen / Mount Stephen", r"George\s+Stephen|Mount\s+Stephen"),
    ("R.B. Angus", r"\bR\.?\s*B\.?\s*Angus\b|Richard\s+(?:Bladworth\s+)?Angus"),
    ("Lord Selkirk", r"\bSelkirk\b"),
    ("Cuthbert Grant", r"Cuthbert\s+Grant"),
    ("Guillaume Sayer", r"\bSayer\b"),
    ("Louis Riel", r"Louis\s+Riel|\bRiel\b"),
    ("Gabriel Dumont", r"Gabriel\s+Dumont|\bDumont\b"),
    ("Lawrence Clarke", r"Lawrence\s+Clarke"),
    ("Hugh Richardson", r"Hugh\s+Richardson"),
    ("Frank Oliver", r"Frank\s+Oliver"),
    ("Clifford Sifton", r"Clifford\s+Sifton|\bSifton\b"),
    ("James Lougheed", r"Lougheed"),
    ("Richard Secord", r"Secord"),
    ("McDougall (Wm / J.A.)", r"McDougall"),
    ("Flora Taylor", r"Flora\s+Taylor"),
    ("Elizabeth Hislop", r"Elizabeth\s+Hislop"),
    ("John Graham", r"John\s+Graham"),
    ("Roger Goulet", r"Goulet"),
    ("N.O. Cote", r"\bN\.?\s*O\.?\s*C[oô]t[eé]\b|Narcisse\s+(?:O\.?\s*)?C[oô]t[eé]"),
    ("W.P.R. Street", r"\bW\.?\s*P\.?\s*R\.?\s*Street\b|William\s+(?:Purvis\s+Rochfort\s+)?Street|Commissioner\s+Street|Justice\s+Street"),
    ("A.E. Forget", r"\bA\.?\s*E\.?\s*Forget\b|Am[eé]d[eé]e\s+(?:E\.?\s*)?Forget|Commissioner\s+Forget"),
    ("A.M. Burgess", r"\bA\.?\s*M\.?\s*Burgess\b|Alexander\s+(?:Mackinnon\s+)?Burgess"),
    ("J.G. Turriff", r"\bJ\.?\s*G\.?\s*Turriff\b|\bTurriff\b"),
    ("Archbishop Tache", r"\bTach[eé]\b"),
    ("Father Lacombe", r"Lacombe"),
    ("Oblates (O.M.I.)", r"Oblat(?:e|es|s)?|\bO\.M\.I\."),
    ("Grey Nuns", r"Grey\s+Nuns|S[oœ]urs\s+Grises"),
    ("NWMP / RCMP", r"\bN\.?W\.?M\.?P\.?\b|\bR\.?C\.?M\.?P\.?\b|Mounted\s+Police"),
    ("Dominion Lands", r"Dominion\s+Lands"),
    ("Manitoba Act", r"Manitoba\s+Act"),
    ("Scrip", r"\bscrip\b"),
    ("Half-breed / Halfbreed", r"half[- ]?breed"),
    ("Road Allowance", r"road\s+allowance"),
    ("Ile-a-la-Crosse", r"[IÎ]le[- ]?[àa][- ]?la[- ]?Crosse"),
    ("UNDRIP / UN Declaration", r"UNDRIP|United\s+Nations\s+Declaration"),
    ("Section 35", r"section\s+35\b|s\.\s*35\b"),
    ("Criminal Code s. 1140", r"\b1140\b"),
]

COMPILED_ACTORS = [(lbl, re.compile(pat, re.I)) for lbl, pat in ACTORS_AND_MECHANISMS]


def html_to_flat_text(raw: str) -> str:
    clean = re.sub(r"<script[^>]*>.*?</script>", " ", raw, flags=re.S | re.I)
    clean = re.sub(r"<style[^>]*>.*?</style>", " ", clean, flags=re.S | re.I)
    clean = re.sub(r"<[^>]+>", " ", clean)
    clean = re.sub(r"[\u200b-\u200f\u202a-\u202e\ufeff\xa0]+", " ", clean)
    clean = re.sub(r"&#x?[0-9a-f]+;|&nbsp;", " ", clean, flags=re.I)
    return re.sub(r"\s+", " ", clean)


def extract_pdf_text(path: Path, max_pages: int = 300) -> tuple[int, str]:
    try:
        doc = pymupdf.open(str(path))
        npages = len(doc)
        chunks = [doc[i].get_text("text") for i in range(min(npages, max_pages))]
        doc.close()
        return npages, re.sub(r"\s+", " ", " ".join(chunks))
    except Exception:
        return 0, ""


def classify_cc39_group(fname: str) -> str:
    fl = fname.lower()
    if any(k in fl for k in ("otipemisiwak", "metis_national", "metis_nation_of_ontario")):
        return "METIS_GOVERNMENT"
    if any(k in fl for k in ("enbridge", "railway_association", "mining_association", "business_council")):
        return "INDUSTRY_PROPONENT"
    if any(k in fl for k in ("ecojustice", "manitoba_eco")):
        return "ENV_LEGAL_NGO"
    return "FIRST_NATIONS_INDIGENOUS_ORG"


def main() -> int:
    KB_DIR.mkdir(parents=True, exist_ok=True)
    # Index all clean artifacts
    metas: list[dict] = []
    for mp in sorted(LEDGER.glob("*.meta.json")):
        if mp.name.endswith("_FAILED.meta.json"):
            continue
        m = json.loads(mp.read_text(encoding="utf-8"))
        aid = (m.get("source_id") or m.get("artifact_id") or "").replace("_", "-").strip()
        fn = (m.get("artifact_filename") or m.get("filename") or "").strip()
        fp = LEDGER / fn
        if not fn or not fp.is_file():
            continue
        raw = fp.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        metas.append({"aid": aid, "fn": fn, "fp": fp, "bytes": len(raw), "sha": sha, "meta": m})

    print(f"Scanning {len(metas)} clean hashed artifacts locally...")

    # 1. CC39 Briefs Asymmetry Matrix
    cc39_terms = [
        ("metis", r"m[eé]tis"),
        ("first_nation", r"first\s+nation"),
        ("indigenous", r"\bindigenous\b"),
        ("section_35", r"section\s+35\b|s\.\s*35\b"),
        ("undrip", r"UNDRIP|United\s+Nations\s+Declaration"),
        ("fpic", r"free,?\s*prior\s+and\s+informed|\bFPIC\b"),
        ("consult", r"\bconsult\w*"),
        ("accommodat", r"\baccommodat\w*"),
        ("one_year_fasttrack", r"one[- ]year|fast[- ]track|12[- ]month|accelerated"),
        ("consult_hub", r"consultation\s+hub"),
        ("region_nat_int", r"region\w*\s+of\s+national\s+interest|national\s+interest"),
        ("oppose_reject", r"\boppos\w*|\breject\w*|\bwithdraw\b"),
        ("amend", r"\bamend\w*"),
    ]
    cc39_rows = []
    for rec in sorted(metas, key=lambda r: (classify_cc39_group(r["fn"]), r["aid"])):
        if "_CC39_Brief_" not in rec["fn"] or not rec["fn"].endswith(".pdf"):
            continue
        npages, txt = extract_pdf_text(rec["fp"], max_pages=100)
        counts = {k: len(re.findall(pat, txt, re.I)) for k, pat in cc39_terms}
        grp = classify_cc39_group(rec["fn"])
        org = rec["fn"].split("_CC39_Brief_", 1)[1].replace(".pdf", "").replace("_", " ")
        cc39_rows.append({
            "artifact_id": rec["aid"],
            "stakeholder_group": grp,
            "organization": org,
            "pages": npages,
            "bytes": rec["bytes"],
            "sha256_16": rec["sha"][:16],
            **counts,
        })

    cc39_csv = KB_DIR / "CC39_Briefs_Asymmetry_Matrix.csv"
    if cc39_rows:
        with cc39_csv.open("w", encoding="utf-8", newline="\n") as f:
            w = csv.DictWriter(f, fieldnames=list(cc39_rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(cc39_rows)

        # Group totals
        grp_tot: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        grp_n: collections.Counter = collections.Counter()
        for r in cc39_rows:
            g = r["stakeholder_group"]
            grp_n[g] += 1
            for k, _ in cc39_terms:
                grp_tot[g][k] += r[k]

        cc_md = [
            "# House `CC39` Bill C-39 Written Briefs — Asymmetry Matrix",
            "",
            f"**Generated locally from `{len(cc39_rows)}` official PDF briefs in `Immutable_Ledger/` (all `PUBLIC_CAPTURE_UNAUTHENTICATED`).**  ",
            "**Note:** Zero MMF or MN-S written briefs appeared in House `CC39` `GetBriefs` (`MET-GAP-070`, 306 total briefs indexed).",
            "",
            "## I. Aggregate Term Totals by Stakeholder Group",
            "",
            "| Stakeholder Group | Briefs | `Métis` | `s. 35` | `UNDRIP` | `FPIC` | `consult*` | `accommodat*` | `1-yr/fast-track` | `consult hub` | `oppose/reject` | `amend*` |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
        for g in ["METIS_GOVERNMENT", "FIRST_NATIONS_INDIGENOUS_ORG", "ENV_LEGAL_NGO", "INDUSTRY_PROPONENT"]:
            if grp_n[g]:
                t = grp_tot[g]
                cc_md.append(
                    f"| `{g}` | {grp_n[g]} | {t['metis']} | {t['section_35']} | {t['undrip']} | {t['fpic']} | {t['consult']} | {t['accommodat']} | {t['one_year_fasttrack']} | {t['consult_hub']} | {t['oppose_reject']} | {t['amend']} |"
                )
        cc_md.extend([
            "",
            "## II. Per-Brief Breakdown",
            "",
            "| Artifact | Group | Organization | pp | SHA-256 (16) | `Métis` | `FN` | `Indig` | `s.35` | `UNDRIP` | `FPIC` | `consult*` | `accomm*` | `1-yr` | `hub` | `amend*` |",
            "| :--- | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ])
        for r in cc39_rows:
            cc_md.append(
                f"| `{r['artifact_id']}` | `{r['stakeholder_group']}` | {r['organization']} | {r['pages']} | `{r['sha256_16']}` | "
                f"{r['metis']} | {r['first_nation']} | {r['indigenous']} | {r['section_35']} | {r['undrip']} | {r['fpic']} | "
                f"{r['consult']} | {r['accommodat']} | {r['one_year_fasttrack']} | {r['consult_hub']} | {r['amend']} |"
            )
        (KB_DIR / "CC39_Briefs_Asymmetry_Matrix.md").write_text("\n".join(cc_md) + "\n", encoding="utf-8", newline="\n")
        print(f"Wrote CC39_Briefs_Asymmetry_Matrix ({len(cc39_rows)} briefs)")

    # 2. Primary-Text Actor Co-Occurrence Web & 3. Extracted Quantities/Instruments
    co_rows = []
    qty_rows = []
    actor_artifact_hits: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
    actor_total_hits: collections.Counter = collections.Counter()

    target_prefixes = ("MET-TXT-", "MET-SCC-", "MET-GAP-033", "MET-GAP-034", "MET-GAP-035",
                       "MET-GAP-037", "MET-GAP-038", "MET-GAP-041", "MET-GAP-043", "MET-GAP-044",
                       "MET-GAP-045", "MET-GAP-046", "MET-GAP-047", "MET-GAP-048", "MET-GAP-049",
                       "MET-GAP-050", "MET-GAP-051", "MET-GAP-055", "MET-GAP-057", "MET-GAP-063", "MET-GAP-064",
                       "MET-GAP-065", "MET-GAP-066", "MET-GAP-067", "MET-GAP-068", "MET-GAP-099", "MET-GAP-100",
                       "MET-GAP-102", "MET-GAP-103", "MET-GAP-105", "MET-GAP-109", "MET-GAP-111", "MET-GAP-011",
                       "MET-GAP-157", "MET-GAP-158", "MET-GAP-159", "MET-GAP-160", "MET-GAP-161", "MET-GAP-162",
                       "MET-GAP-163", "MET-GAP-164",
                       "MET-ALT-002", "MET-ALT-003", "MET-ALT-004", "MET-ALT-006", "MET-ALT-007",
                       "MET-ALT-012", "MET-ALT-013")

    money_rx = re.compile(r"(?:\$[0-9][0-9,\.]*(?:\s*(?:million|billion|thousand))?|£[0-9][0-9,\.]*|\b[0-9][0-9,]{2,}\s+acres\b)", re.I)
    rg_stat_rx = re.compile(r"(?:\bRG\s*(?:13|15|10|2|18)[^.;\n]{0,40}|\bS\.C\.\s+\d{4},\s*c\.\s*\d+|\b\d+(?:\s*&\s*\d+)?\s+Vict\.,?\s*c\.\s*\d+|\b\d+[-–]\d+\s+Geo\.\s*V,?\s*c\.\s*\d+|\bLiber\s+\d+,?\s*Folio\s+\d+)", re.I)

    scanned_docs = 0
    for rec in metas:
        if not (rec["aid"].startswith(target_prefixes) or rec["fn"].startswith(target_prefixes)):
            continue
        suf = rec["fp"].suffix.lower()
        if suf == ".pdf":
            # skip 420-pp scanned image-heavy 1921 statute OCR dup (already covered by MET-TXT-016)
            if rec["aid"] == "MET-GAP-060":
                continue
            _, txt = extract_pdf_text(rec["fp"], max_pages=140)
        elif suf == ".html":
            txt = html_to_flat_text(rec["fp"].read_text(encoding="utf-8", errors="replace"))
        else:
            txt = rec["fp"].read_text(encoding="utf-8", errors="replace")
        if len(txt) < 100:
            continue
        scanned_docs += 1

        # Actor/mechanism hit counts
        for lbl, rx in COMPILED_ACTORS:
            c = len(rx.findall(txt))
            if c:
                actor_total_hits[lbl] += c
                actor_artifact_hits[lbl].append((rec["aid"], c))

        # Quantities & archival/statutory instruments (capped cleanly at 12 unique each per artifact)
        seen_q = set()
        for kind, rx in [("QUANTITY_OR_ACREAGE", money_rx), ("STATUTE_OR_ARCHIVAL_REF", rg_stat_rx)]:
            cnt = 0
            for m in rx.finditer(txt):
                val = re.sub(r"\s+", " ", m.group(0)).strip()
                key = (kind, val.lower())
                if key in seen_q:
                    continue
                seen_q.add(key)
                ctx = re.sub(r"\s+", " ", txt[max(0, m.start() - 55):m.end() + 75]).strip()
                qty_rows.append({
                    "artifact_id": rec["aid"],
                    "sha256_16": rec["sha"][:16],
                    "extract_type": kind,
                    "extracted_value": val[:120],
                    "context_snippet": ctx[:180],
                    "review_status": "EXTRACTED_RAW_PENDING_COUNSEL_REVIEW",
                })
                cnt += 1
                if cnt >= 12:
                    break

    for lbl, _ in ACTORS_AND_MECHANISMS:
        arts = sorted(actor_artifact_hits[lbl], key=lambda x: (-x[1], x[0]))
        co_rows.append({
            "actor_or_mechanism": lbl,
            "total_mentions": actor_total_hits[lbl],
            "distinct_artifacts": len(arts),
            "top_artifacts": "; ".join(f"{a}({c})" for a, c in arts[:10]),
        })
    co_rows.sort(key=lambda r: (-r["distinct_artifacts"], -r["total_mentions"]))

    with (KB_DIR / "Primary_Text_Actor_Cooccurrence_Web.csv").open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=list(co_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(co_rows)

    co_md = [
        "# Primary-Text Actor & Mechanism Co-Occurrence Web",
        "",
        f"**Locally mined across `{scanned_docs}` core primary books, royal commissions, SCC judgments, court filings, statutes & treaties inside `Immutable_Ledger/`.**  ",
        "**Status:** `PUBLIC_CAPTURE_UNAUTHENTICATED` — automated regex hit counts for research triage; counsel/researchers confirm exact evidentiary context.",
        "",
        "| Rank | Actor / Institution / Mechanism | Distinct Artifacts | Total Mentions | Top Local Hashed Artifacts (`id(hits)`) |",
        "| :---: | :--- | :---: | :---: | :--- |",
    ]
    for i, r in enumerate(co_rows, 1):
        co_md.append(f"| {i} | {r['actor_or_mechanism']} | {r['distinct_artifacts']} | {r['total_mentions']:,} | `{r['top_artifacts']}` |")
    (KB_DIR / "Primary_Text_Actor_Cooccurrence_Web.md").write_text("\n".join(co_md) + "\n", encoding="utf-8", newline="\n")

    with (KB_DIR / "Extracted_Quantities_and_Instruments_Index.csv").open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["artifact_id", "sha256_16", "extract_type", "extracted_value", "context_snippet", "review_status"],
            lineterminator="\n",
        )
        w.writeheader()
        w.writerows(qty_rows)

    print(f"Scanned core docs: {scanned_docs} | Actor rows: {len(co_rows)} | Extracted quantities/refs: {len(qty_rows)}")

    # 4. Append refreshed v3 cross-reference index footer to Captured_Primary_Evidence_Digest.md (preserving prior sections!)
    dig_path = KB_DIR / "Captured_Primary_Evidence_Digest.md"
    if dig_path.is_file():
        cur = dig_path.read_text(encoding="utf-8")
        marker_s = "<!-- AUTO-PHASE-G-MINER:START -->"
        marker_e = "<!-- AUTO-PHASE-G-MINER:END -->"
        block = "\n".join([
            marker_s,
            "",
            "## Phase F-5 / F-6 / F-7 / G Full-Ledger Local Mining Extension (v3)",
            "",
            f"- **Total clean hashed artifacts in `Immutable_Ledger/`:** **`{len(metas)}`** (see `Honest_Gaps_and_Archival_Worklist.md` §4 for live byte/prefix totals).",
            f"- **House `CC39` Bill C-39 Briefs Asymmetry Matrix:** `CC39_Briefs_Asymmetry_Matrix.{{csv,md}}` (**`{len(cc39_rows)}`** official PDF briefs quantified; `0` MMF/MN-S briefs in `CC39`).",
            f"- **Senate `CSCF` Bill C-39 Briefs:** **42** unique Indigenous/Métis/FN/IBA/IUOE/Kwasniak PDFs (`MET-GAP-112`–`155`, 2 duplicate downloads relocated to `X:\\scratch\\`) + `MET-GAP-156` (158-org DOM index).",
            f"- **Primary-Text Actor & Mechanism Co-Occurrence Web:** `Primary_Text_Actor_Cooccurrence_Web.{{csv,md}}` (**`{scanned_docs}`** core primary texts/judgments/commissions mined across **`{len(co_rows)}`** actors/institutions/mechanisms).",
            f"- **Extracted Quantities, Acreage, Statutory & Archival Refs:** `Extracted_Quantities_and_Instruments_Index.csv` (**`{len(qty_rows)}`** raw pin-cited entries, all `EXTRACTED_RAW_PENDING_COUNSEL_REVIEW`; restitution pool remains **`UNQUANTIFIED`**).",
            "",
            marker_e,
        ])
        if marker_s in cur and marker_e in cur:
            updated = cur[:cur.index(marker_s)] + block + cur[cur.index(marker_e) + len(marker_e):]
        else:
            updated = cur.rstrip() + "\n\n" + block + "\n"
        dig_path.write_text(updated, encoding="utf-8", newline="\n")
        print("Updated Captured_Primary_Evidence_Digest.md (marker-safe v3 extension).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
