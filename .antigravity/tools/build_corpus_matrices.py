#!/usr/bin/env python3
"""
Master Corpus Builder & Matrix Regenerator — Prairie Metis Master Litigation
Reads curated vector definitions (_seed_vectors_part1.py + _seed_vectors_part2.py),
binds live SHA-256 hashes from 03_Evidentiary_Exhibits/Immutable_Ledger/*.meta.json,
enforces 100% bidirectional linked_vectors symmetry, writes sharded YAML vector index,
and regenerates ALL knowledge-base matrices, timelines, actor-node networks,
cross-era correlation graph, source-family matrix, honest gaps worklist, and
14 thematic stratum crosswalks (CSV + MD + DOCX).

Strict doctrine compliance:
- Zero fabrication.
- Strict status discipline: PUBLIC_CAPTURE_UNAUTHENTICATED only when backed by
  a local hashed artifact in Immutable_Ledger/; otherwise PENDING_PRIMARY_SOURCE.
- Strict Unix LF line endings across all generated text files.
"""
from __future__ import annotations

import collections
import csv
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml
from docx import Document
from docx.shared import Inches, Pt, RGBColor

THIS_DIR = Path(__file__).resolve().parent
REPO_ROOT = THIS_DIR.parents[1]
sys.path.insert(0, str(THIS_DIR))

from _seed_vectors_part1 import VECTORS_PART1
from _seed_vectors_part2 import VECTORS_PART2

VECTOR_DIR = REPO_ROOT / ".antigravity" / "knowledge" / "vector-index"
KB_DIR = REPO_ROOT / "00_Master_Knowledge_Base"
LEDGER_DIR = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
BINDINGS_FILE = REPO_ROOT / ".antigravity" / "datasets" / "vector_artifact_bindings.yaml"
TODAY = "2026-12-30"
NOW_ISO = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
AUTO_STATS_START = "<!-- AUTO-LEDGER-STATS:START -->"
AUTO_STATS_END = "<!-- AUTO-LEDGER-STATS:END -->"

# 14 thematic stratum crosswalk groupings (covering all 18 category tags cleanly)
STRATA = [
    ("01_Bill_C39_and_Omnibus_Legislative_Continuum", "Bill C-39 & Omnibus Legislative Continuum",
     lambda v: v["category"] in {"Bill C-39 & Omnibus Legislative Continuum", "Legislation & Omnibus Statutes"}),
    ("02_Rupert_Land_HBC_and_NWC_Fur_Trade_Monopoly", "Rupert's Land, HBC & NWC Fur-Trade Monopoly",
     lambda v: v["category"] in {"Royal Charters & Territorial Transfers"} or "Hudson's Bay" in v["vector_name"] or "HBC" in v["vector_name"] or "NWC" in v["vector_name"]),
    ("03_Manitoba_Act_1870_and_Section_31_32_Breaches", "Manitoba Act 1870 & Section 31/32 Breaches",
     lambda v: v["category"] == "Manitoba Act 1870 & Section 31/32 Breaches" or "Manitoba Act" in v["vector_name"]),
    ("04_Scrip_Commissions_and_Land_Speculation_Syndicates", "Scrip Commissions & Land Speculation Syndicates",
     lambda v: v["category"] == "Scrip Commissions & Land Speculation Syndicates" or "Scrip" in v["vector_name"]),
    ("05_Banking_Syndicates_BMO_and_Montreal_Capital", "Banking Syndicates, BMO & Montreal Capital",
     lambda v: v["category"] in {"Banking Syndicates, BMO & Montreal Capital", "Corporate, Banking & Railway Extraction"}),
    ("06_Railways_CPR_CN_and_Corridor_Dispossession", "Railways, CPR/CN & Corridor Dispossession",
     lambda v: v["category"] == "Railways, CPR/CN & Corridor Dispossession" or "CPR" in v["vector_name"] or "Railway" in v["vector_name"]),
    ("07_Dominion_Lands_Homestead_and_Road_Allowance_Strata", "Dominion Lands, Homestead & Road Allowance",
     lambda v: v["category"] in {"Dominion Lands, Homestead & Road Allowance", "Language, Cultural Assimilation & Road Allowance", "Tax, Fiscal & Intergenerational Wealth Transfer"}),
    ("08_Military_NWMP_RCMP_and_1885_Suppression_Apparatus", "Military, NWMP/RCMP & 1885 Suppression",
     lambda v: v["category"] == "Military, NWMP/RCMP & 1885 Suppression Apparatus" or v["year_start"] == 1885 and v["year_end"] in (1885, 1886)),
    ("09_Residential_Boarding_Day_Schools_and_Church_Networks", "Residential, Boarding, Day Schools & Church Networks",
     lambda v: v["category"] in {"Residential, Boarding, Day Schools & Child Welfare", "Church & Missionary Institutions"}),
    ("10_Judicial_Precedents_Powley_MMF_Daniels_and_Limitations", "Judicial Precedents — Powley, MMF, Daniels & Limitations",
     lambda v: v["category"] in {"Judicial Precedents & Treason Trials", "Constitutional & Section 35 Jurisprudence"}),
    ("11_Criminal_Code_1921_Amendment_and_Statutory_Shields", "Criminal Code 1921 Amendment & Statutory Shields",
     lambda v: v["category"] == "Criminal Code, Limitations & Statutory Shields"),
    ("12_Alberta_Metis_Settlements_and_Provincial_Regimes", "Alberta Metis Settlements & Provincial Regimes",
     lambda v: v["category"] == "Alberta Metis Settlements & Provincial Regimes" or "Betterment" in v["vector_name"] or "Ewing" in v["vector_name"]),
    ("13_Energy_Pipelines_Hydro_Mining_and_Modern_Extraction", "Energy, Pipelines, Hydro, Mining & Modern Extraction",
     lambda v: v["category"] == "Energy, Pipelines, Hydro, Mining & Corridors"),
    ("14_International_Law_UNDRIP_ICCPR_ICESCR_and_IACHR", "International Law, UNDRIP, ICCPR, ICESCR & IACHR",
     lambda v: v["category"] in {"International Law, UNDRIP, ICCPR & IACHR", "Modern Self-Government & Consultation Conflicts", "Metis Governance, Resistance & Treaties", "Harvesting, Hunting & Economic Subjugation"}),
]

# Tier-2 repo-documented successor & modern corporate/institutional entities sidecar
TIER2_ENTITIES = [
    {
        "entity": "Hudson's Bay Company (Modern Successor Real-Estate/Retail Lineage)",
        "category": "CORPORATION_EXTRACTIVE_RAIL_LAND",
        "traceability_tier": 2,
        "detection_method": "repo-documentation",
        "repository_sources": ["The_418-Year_Colonization_and_Subjugation_Thesis.md", "00_Master_Knowledge_Base/Cross_Era_Correlation_Graph.md"],
        "relational_vector_ids": ["MET-VEC-0010", "MET-VEC-0042", "MET-VEC-0045", "MET-VEC-0084"],
        "relational_vector_note": "Corporate lineage from 1670 Royal Charter and 1869 £300,000 + 1/20th Fertile Belt Deed of Surrender.",
    },
    {
        "entity": "BMO Financial Group (Bank of Montreal Corporate Successor)",
        "category": "BANK_FINANCIAL_INSTITUTION",
        "traceability_tier": 2,
        "detection_method": "repo-documentation",
        "repository_sources": ["The_418-Year_Colonization_and_Subjugation_Thesis.md", "02_Discovery_and_Evidentiary/Master_Archival_Production_and_Subpoena_Schedule.md"],
        "relational_vector_ids": ["MET-VEC-0078", "MET-VEC-0079", "MET-VEC-0081", "MET-VEC-0108"],
        "relational_vector_note": "Acquired Merchants Bank of Canada (1922); historical archive holds CPR/scrip-era financing records.",
    },
    {
        "entity": "Royal Bank of Canada (Successor to Union Bank of Canada, 1925)",
        "category": "BANK_FINANCIAL_INSTITUTION",
        "traceability_tier": 2,
        "detection_method": "repo-documentation",
        "repository_sources": ["02_Discovery_and_Evidentiary/Master_Archival_Production_and_Subpoena_Schedule.md"],
        "relational_vector_ids": ["MET-VEC-0108"],
        "relational_vector_note": "Absorbed Union Bank of Canada (active in Prairie scrip/mortgage financing).",
    },
    {
        "entity": "Canadian Imperial Bank of Commerce (CIBC — Successor to Canadian Bank of Commerce & Imperial Bank)",
        "category": "BANK_FINANCIAL_INSTITUTION",
        "traceability_tier": 2,
        "detection_method": "repo-documentation",
        "repository_sources": ["02_Discovery_and_Evidentiary/Master_Archival_Production_and_Subpoena_Schedule.md"],
        "relational_vector_ids": ["MET-VEC-0108", "MET-VEC-0120"],
        "relational_vector_note": "Predecessor banks financed Canadian Northern Railway and Prairie land-mortgage markets.",
    },
    {
        "entity": "Canadian Pacific Kansas City (CPKC — Corporate Successor to CPR 1881)",
        "category": "CORPORATION_EXTRACTIVE_RAIL_LAND",
        "traceability_tier": 2,
        "detection_method": "repo-documentation",
        "repository_sources": ["The_418-Year_Colonization_and_Subjugation_Thesis.md", "00_Master_Knowledge_Base/Cross_Era_Correlation_Graph.md"],
        "relational_vector_ids": ["MET-VEC-0081", "MET-VEC-0083", "MET-VEC-0209", "MET-VEC-0235"],
        "relational_vector_note": "Formed by 2023 CPR-KCS merger; direct freight-corridor lineage from $25M + 25M-acre 1881 charter.",
    },
    {
        "entity": "Nutrien Ltd. (Successor to Potash Corporation of Saskatchewan)",
        "category": "CORPORATION_EXTRACTIVE_RAIL_LAND",
        "traceability_tier": 2,
        "detection_method": "repo-documentation",
        "repository_sources": ["00_Master_Knowledge_Base/Cross_Era_Correlation_Graph.md"],
        "relational_vector_ids": ["MET-VEC-0165", "MET-VEC-0213"],
        "relational_vector_note": "Post-1930 NRTA Saskatchewan subsurface potash beneficiary.",
    },
    {
        "entity": "Major Projects Office (Federal Fast-Track Entity — Bill C-5 / Bill C-39)",
        "category": "GOVERNMENT_FEDERAL_CROWN",
        "traceability_tier": 2,
        "detection_method": "repo-documentation",
        "repository_sources": ["Bill_C-39_Retroactive_Genealogy_Compendium.md", "01_Pleadings_and_Complaints/Draft_Application_Judicial_Review_Bill_C39.md"],
        "relational_vector_ids": ["MET-VEC-0226", "MET-VEC-0233"],
        "relational_vector_note": "Coordinates Projects/Regions of National Interest under S.C. 2025, c. 2 and S.C. 2026, c. 36.",
    },
    {
        "entity": "Bennett Jones LLP (Historical Firm Lineage from Lougheed & Bennett)",
        "category": "OTHER_ACTOR_NODE",
        "traceability_tier": 2,
        "detection_method": "repo-documentation",
        "repository_sources": ["00_Master_Knowledge_Base/Cross_Era_Correlation_Graph.md"],
        "relational_vector_ids": ["MET-VEC-0123", "MET-VEC-0132", "MET-VEC-0133"],
        "relational_vector_note": "Historical successor note only — zero allegation of modern wrongdoing; noted strictly for archival corporate lineage.",
    },
]


def scan_ledger_summary() -> dict:
    """Scan Immutable_Ledger/*.meta.json across all sidecar schemas and verify SHA-256 + PDF magic bytes."""
    summary: dict = {
        "captured": {},
        "total_clean_artifacts": 0,
        "total_bytes": 0,
        "total_mb": 0.0,
        "sidecar_count": 0,
        "failed_receipts": 0,
        "missing_files": [],
        "hash_mismatches": [],
        "bad_pdfs": [],
        "verified_count": 0,
        "unauthenticated_count": 0,
        "scc_pdfs": 0,
        "cc39_brief_pdfs": 0,
        "primary_texts": 0,
        "rcap_vols": 0,
        "trc_files": 0,
        "by_prefix": collections.Counter(),
    }
    if not LEDGER_DIR.exists():
        return summary

    for mp in sorted(LEDGER_DIR.glob("*.meta.json")):
        summary["sidecar_count"] += 1
        if mp.name.endswith("_FAILED.meta.json"):
            summary["failed_receipts"] += 1
            continue
        meta = json.loads(mp.read_text(encoding="utf-8"))
        # Normalize both legacy (Phase F–F-4 / SCC 001-016) and newer (Phase F-5/F-6 / SCC 017) schemas
        sid = (meta.get("source_id") or meta.get("artifact_id") or "").strip()
        fname = (meta.get("artifact_filename") or meta.get("filename") or "").strip()
        status = (meta.get("verification_status") or meta.get("evidentiary_status") or "").strip()
        expected_sha = (meta.get("sha256") or "").strip()
        if not fname:
            summary["missing_files"].append(mp.name)
            continue
        fpath = LEDGER_DIR / fname
        if not fpath.exists():
            summary["missing_files"].append(fname)
            continue

        raw = fpath.read_bytes()
        actual_sha = hashlib.sha256(raw).hexdigest()
        size = len(raw)
        if not expected_sha or actual_sha != expected_sha:
            summary["hash_mismatches"].append(fname)
            continue
        if fpath.suffix.lower() == ".pdf" and not raw.startswith(b"%PDF-"):
            summary["bad_pdfs"].append(fname)

        summary["total_clean_artifacts"] += 1
        summary["total_bytes"] += size
        if status == "VERIFIED":
            summary["verified_count"] += 1
        elif status == "PUBLIC_CAPTURE_UNAUTHENTICATED":
            summary["unauthenticated_count"] += 1

        norm_id = sid.replace("_", "-")
        parts = norm_id.split("-")
        prefix = "-".join(parts[:2]) if len(parts) >= 2 else (norm_id or "UNKNOWN")
        summary["by_prefix"][prefix] += 1

        if fname.startswith("MET-SCC-") and fpath.suffix.lower() == ".pdf" and raw.startswith(b"%PDF-"):
            summary["scc_pdfs"] += 1
        if "_CC39_Brief_" in fname and fpath.suffix.lower() == ".pdf" and raw.startswith(b"%PDF-"):
            summary["cc39_brief_pdfs"] += 1
        if fname.startswith("MET-TXT-"):
            summary["primary_texts"] += 1
        if "_RCAP_" in fname:
            summary["rcap_vols"] += 1
        if "_TRC_" in fname:
            summary["trc_files"] += 1

        if sid and status == "PUBLIC_CAPTURE_UNAUTHENTICATED":
            summary["captured"][norm_id] = {
                "source_id": norm_id,
                "artifact_filename": fname,
                "sha256": actual_sha,
                "bytes": size,
                "verification_status": status,
            }

    summary["total_mb"] = round(summary["total_bytes"] / (1024 * 1024), 2)
    return summary


def load_captured_hashes() -> dict[str, dict]:
    """Read real SHA-256 sidecars from Immutable_Ledger/ (captured artifacts only)."""
    return scan_ledger_summary()["captured"]


def build_auto_ledger_stats_block(summary: dict, total_vectors: int, single_fam_count: int) -> str:
    """Render deterministic live-inventory Markdown bounded by AUTO_STATS markers."""
    prefix_rows = [
        f"| `{pfx}` | {cnt} |" for pfx, cnt in sorted(summary["by_prefix"].items())
    ]
    lines = [
        AUTO_STATS_START,
        f"*Auto-generated from `Immutable_Ledger/*.meta.json` by `build_corpus_matrices.py` ({NOW_ISO}). Curated notes outside these markers are never overwritten.*",
        "",
        "| Live Metric | Value |",
        "| :--- | ---: |",
        f"| **Clean Hashed Artifacts** | **{summary['total_clean_artifacts']}** (`{summary['total_mb']:.2f} MB`, `{summary['total_bytes']:,} B`) |",
        f"| **Historical `*_FAILED.meta.json` Audit Receipts** | {summary['failed_receipts']} |",
        f"| **Official SCC PDFs (`MET-SCC-*.pdf`, `%PDF-` verified)** | {summary['scc_pdfs']} |",
        f"| **House `CC39` Bill C-39 Brief PDFs** | {summary['cc39_brief_pdfs']} |",
        f"| **Primary-Text OCR Captures (`MET-TXT-*`)** | {summary['primary_texts']} |",
        f"| **RCAP (1996) Volume Captures / TRC Vol. 3 Captures** | {summary['rcap_vols']} / {summary['trc_files']} |",
        f"| **Status (`PUBLIC_CAPTURE_UNAUTHENTICATED` / `VERIFIED`)** | `{summary['unauthenticated_count']}` / **`{summary['verified_count']}`** |",
        f"| **SHA-256 Mismatches / Missing Files / Non-PDF Headers** | `{len(summary['hash_mismatches'])}` / `{len(summary['missing_files'])}` / `{len(summary['bad_pdfs'])}` |",
        f"| **Vectors Citing `<2` Source Families** | **{single_fam_count} / {total_vectors}** |",
        "",
        "| Artifact Prefix | Clean Count |",
        "| :--- | ---: |",
        *prefix_rows,
        AUTO_STATS_END,
    ]
    return "\n".join(lines)


def update_honest_gaps_worklist(path: Path, stats_block: str, single_fam_count: int, total_vectors: int) -> str:
    """Safely update only the marker-bounded live-stats block; preserve 100% of curated prose."""
    if path.exists():
        existing = path.read_text(encoding="utf-8")
        start_idx = existing.find(AUTO_STATS_START)
        end_idx = existing.find(AUTO_STATS_END)
        if start_idx != -1 and end_idx != -1 and start_idx < end_idx:
            after_end = end_idx + len(AUTO_STATS_END)
            updated = existing[:start_idx] + stats_block + existing[after_end:]
            path.write_text(updated, encoding="utf-8", newline="\n")
            return "replaced_markers"
        # Existing file without markers: append live section without modifying curated text
        sep = "" if existing.endswith("\n") else "\n"
        updated = existing + sep + "\n## Live Ledger Inventory (Auto-Generated)\n\n" + stats_block + "\n"
        path.write_text(updated, encoding="utf-8", newline="\n")
        return "appended_markers"

    # File does not exist yet: write a minimal, non-stale scaffold with live stats markers
    scaffold = "\n".join([
        "# Honest Gaps & Phase F/G Archival Acquisition Worklist",
        "",
        f"**Updated:** {TODAY}  ",
        "**Doctrine:** Missing records, bot-gated endpoints, and unquantified damage figures are logged transparently here — NEVER papered over with invented citations or amounts, and NEVER silently skipped.",
        "",
        "## Live Ledger Inventory (Auto-Generated)",
        "",
        stats_block,
        "",
        "## Curated Gap & Archival Notes",
        f"- Currently **{single_fam_count} of {total_vectors}** vectors cite `<2` source families (flagged for Phase G citation binding).",
        "- All historic land-loss, scrip-discount, tax-sale, resource-royalty, and intergenerational harm totals remain strictly **`UNQUANTIFIED`** pending vetted forensic-economic methodology.",
        "",
    ])
    path.write_text(scaffold, encoding="utf-8", newline="\n")
    return "created_scaffold"


def classify_actor(name: str) -> str:
    n = name.lower()
    if any(k in n for k in ["bank", "mortgage", "financial society", "credit", "morton rose", "kohn reinach"]):
        return "BANK_FINANCIAL_INSTITUTION"
    if any(k in n for k in ["company", "hbc", "hudson's bay", "railway", "cpr", "cpkc", "cn ", "cnrl", "suncor", "syncrude", "imperial oil", "enbridge", "tc energy", "nutrien", "cameco", "orano", "nexgen", "denison", "bhp", "sio silica", "royalite", "hydro", "saskpower", "altalink", "fortis", "eldorado", "abasand", "trans mountain", "kinder morgan", "grain exchange", "elevator", "syndicate", "merchant", "tanner", "mcdougall & secord", "lougheed & bennett", "weyerhaeuser", "taseko"]):
        return "CORPORATION_EXTRACTIVE_RAIL_LAND"
    if any(k in n for k in ["oblate", "grey nun", "diocese", "church", "anglican", "methodist", "presbyterian", "recollet", "mission", "school", "hospital", "sanatori"]):
        return "CHURCH_EDUCATIONAL_INSTITUTION"
    if any(k in n for k in ["united nations", "un ", "iachr", "organization of american states", "oas", "cerd", "cescr", "human rights committee"]):
        return "MULTILATERAL_HUMAN_RIGHTS"
    if any(k in n for k in ["court", "committee", "commission", "nwmp", "rcmp", "militia", "war office", "armed forces", "expeditionary", "penitentiary", "board", "regulator", "cnsc", "iaac", "impact assessment agency", "prosecut", "police", "warden"]):
        return "COURT_COMMISSION_POLICE"
    if any(k in n for k in ["metis", "métis", "mmf", "mn-s", "mna", "mno", "mnc", "otipemisiwak", "msgc", "cree", "ojibwe", "assiniboine", "saulteaux", "dene", "innu", "algonquin", "wendat", "blackfoot", "dakota", "nakoda", "tsilhqot", "haida", "nisga", "blood tribe", "gitxsan", "afn", "ubcic", "idle no more", "convention of forty", "exovedate", "provisional government", "native council", "congress of aboriginal", "assembly of first", "indigenous", "first nations", "bois-brule", "coureurs des bois", "freemen", "country-born", "settlement"]):
        return "METIS_INDIGENOUS_POLITY"
    if any(k in n for k in ["parliament of canada", "house of commons", "senate of canada", "government of canada", "dominion", "department of", "dept.", "privy council", "governor general", "governor in council", "cirnac", "aandc", "treasury board", "transport canada", "labour canada", "major projects office", "pfra", "soldier settlement", "census", "statistics", "correctional", "british parliament", "colonial office", "british crown", "kingdom of", "french crown", "united states", "global restitution"]):
        return "GOVERNMENT_FEDERAL_CROWN"
    if any(k in n for k in ["government of manitoba", "government of saskatchewan", "government of alberta", "government of british columbia", "government of ontario", "manitoba legislature", "alberta legislature", "municipal", "city of winnipeg", "province of canada", "council of assiniboia", "north-west council", "sovereign council", "provincial", "rural municipal", "county"]):
        return "GOVERNMENT_PROVINCIAL_COLONIAL"
    if any(k in n for k in ["act", "bill ", "treaty", "proclamation", "charter", "code", "order", "bulletin", "orange order", "canada first"]):
        return "LEGAL_POLICY_INSTRUMENT"
    # Individuals vs collective descriptors
    if any(k in n for k in ["sir ", "lord ", "earl ", "king ", "prince ", "cardinal ", "bishop ", "fr.", "rev.", "col.", "maj.-gen.", "lt.-col.", "lt.-gov.", "supt.", "capt.", "hon.", "justice ", "judge ", "chief ", "premier ", "senator ", "magistrate ", "recorder ", "pm ", "prime minister ", "minister "]):
        return "PERSON_CROWN_POLITICAL_OR_OFFICIAL"
    if re.match(r"^[A-Z][a-zA-Z'\-]+(\s+[A-Z]\.?\s*|\s+[a-z\-]+\s+)?[A-Z][a-zA-Z'\-]+$", name.strip()):
        return "PERSON_NAMED_INDIVIDUAL"
    return "OTHER_ACTOR_NODE"


def write_docx_table(path: Path, title: str, subtitle: str, headers: list[str], rows: list[list[str]], note: str = "") -> None:
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.5)
        section.right_margin = Inches(0.5)

    p_banner = doc.add_paragraph()
    r = p_banner.add_run("DRAFT FOR QUALIFIED COUNSEL REVIEW ONLY — NOT FILED — PHASE H SIGN-OFF REQUIRED")
    r.bold = True
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(0x8B, 0x00, 0x00)

    h = doc.add_heading(title, level=1)
    h.alignment = 0
    if subtitle:
        ps = doc.add_paragraph(subtitle)
        ps.runs[0].italic = True
        ps.runs[0].font.size = Pt(9)
    if note:
        pn = doc.add_paragraph(note)
        pn.runs[0].font.size = Pt(8.5)

    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Light Grid Accent 1"
    for idx, text in enumerate(headers):
        cell = table.rows[0].cells[idx]
        cell.text = str(text)
        for p in cell.paragraphs:
            for run in p.runs:
                run.bold = True
                run.font.size = Pt(7.5)
    for row_vals in rows:
        cells = table.add_row().cells
        for idx, val in enumerate(row_vals):
            cells[idx].text = str(val)[:600]
            for p in cells[idx].paragraphs:
                for run in p.runs:
                    run.font.size = Pt(7.0)
    doc.save(str(path))


def load_artifact_bindings() -> dict[str, dict]:
    """Load declarative primary/supporting artifact bindings YAML (modular across sister repos)."""
    if not BINDINGS_FILE.exists():
        return {}
    raw = yaml.safe_load(BINDINGS_FILE.read_text(encoding="utf-8")) or {}
    return dict(raw.get("bindings") or {})


def main() -> int:
    VECTOR_DIR.mkdir(parents=True, exist_ok=True)
    KB_DIR.mkdir(parents=True, exist_ok=True)

    ledger_summary = scan_ledger_summary()
    captured = ledger_summary["captured"]
    print(
        f"Verified Immutable_Ledger: clean={ledger_summary['total_clean_artifacts']} "
        f"({ledger_summary['total_mb']:.2f} MB), failed_receipts={ledger_summary['failed_receipts']}, "
        f"vector_bindable={len(captured)}, mismatches={len(ledger_summary['hash_mismatches'])}"
    )

    raw_vectors = list(VECTORS_PART1) + list(VECTORS_PART2)
    by_id: dict[str, dict] = {}
    dupes = []
    for vec in raw_vectors:
        vid = vec["vector_id"]
        if vid in by_id:
            dupes.append(vid)
        by_id[vid] = dict(vec)
    if dupes:
        raise ValueError(f"Duplicate vector IDs detected: {dupes}")
    print(f"Total distinct vectors loaded: {len(by_id)}")

    # Enforce 100% bidirectional linked_vectors symmetry (and strip self-links)
    missing_refs = []
    adj: dict[str, set[str]] = {vid: set() for vid in by_id}
    for vid, vec in by_id.items():
        for target in vec.get("linked_vectors", []):
            if target == vid:
                continue
            if target not in by_id:
                missing_refs.append((vid, target))
            else:
                adj[vid].add(target)
                adj[target].add(vid)
    if missing_refs:
        raise ValueError(f"Broken linked_vectors references: {missing_refs[:20]}")

    # Hydrate declarative artifact bindings + hardened omega metadata + deterministic record_sha256
    bindings = load_artifact_bindings()
    print(f"Loaded declarative bindings: {len(bindings)} vectors from {BINDINGS_FILE.name}")
    bound_artifact_ids: set[str] = set()
    vectors: list[dict] = []
    for vid in sorted(by_id.keys()):
        vec = by_id[vid]
        vec["linked_vectors"] = sorted(adj[vid])
        bspec = bindings.get(vid, {})
        # Apply primary override from declarative manifest when verified locally
        override_primary = bspec.get("primary_artifact_id")
        if override_primary:
            norm_override = override_primary.replace("_", "-")
            if norm_override not in captured:
                raise ValueError(f"Binding primary_artifact_id {norm_override} for {vid} not verified in Immutable_Ledger/")
            vec["source_artifact_id"] = norm_override
        art_id = (vec.get("source_artifact_id") or "").replace("_", "-") or None
        vec["source_artifact_id"] = art_id
        if art_id and art_id in captured:
            vec["source_artifact_hash"] = captured[art_id]["sha256"]
            vec["source_artifact_file"] = captured[art_id]["artifact_filename"]
            vec["status"] = "PUBLIC_CAPTURE_UNAUTHENTICATED"
            bound_artifact_ids.add(art_id)
        else:
            vec["source_artifact_hash"] = None
            vec["source_artifact_file"] = None
            vec["status"] = "PENDING_PRIMARY_SOURCE"

        # Bind supporting locally hashed artifacts (schema-uniform across all vectors)
        sup_ids = sorted({
            s.replace("_", "-")
            for s in (bspec.get("supporting_artifact_ids") or [])
            if s and s.replace("_", "-") != art_id
        })
        for sid in sup_ids:
            if sid not in captured:
                raise ValueError(f"Binding supporting_artifact_id {sid} for {vid} not verified in Immutable_Ledger/")
            bound_artifact_ids.add(sid)
        vec["supporting_artifact_ids"] = sup_ids
        vec["supporting_artifact_hashes"] = {sid: captured[sid]["sha256"] for sid in sup_ids}

        # Merge genuinely corroborated source families from bound local artifacts (deduplicated, order-preserved)
        fams = list(vec.get("source_families") or [])
        for nf in (bspec.get("add_source_families") or []):
            if nf and nf not in fams:
                fams.append(nf)
        vec["source_families"] = fams

        vec["verification_agent"] = "prairie-metis-corpus-builder"
        vec["verification_authority"] = "CUBA_BASELINE_STANDARD / Vector-Node Doctrine (Phase H counsel review required)"
        vec["hardened_date"] = TODAY

        # Compute deterministic record digest (distinct from source_artifact_hash!)
        canonical = json.dumps(
            {k: vec[k] for k in sorted(vec.keys()) if k != "record_sha256"},
            sort_keys=True,
            ensure_ascii=False,
        ).encode("utf-8")
        vec["record_sha256"] = hashlib.sha256(canonical).hexdigest()
        vectors.append(vec)
    print(f"Bound unique ledger artifacts: {len(bound_artifact_ids)} / {len(captured)} (orphans={len(set(captured) - bound_artifact_ids)})")

    # Clear old shard files ONLY? Wait — policy says never delete! We overwrite vectors-0001-0050.yaml
    # and write exact non-overlapping shards.
    shard_specs = [
        ("vectors-0001-0050.yaml", "0001-0050", 0, 50),
        ("vectors-0051-0100.yaml", "0051-0100", 50, 100),
        ("vectors-0101-0150.yaml", "0101-0150", 100, 150),
        ("vectors-0151-0200.yaml", "0151-0200", 150, 200),
        ("vectors-0201-0240.yaml", "0201-0240", 200, len(vectors)),
    ]
    vec_to_shard: dict[str, str] = {}
    for fname, frange, s, e in shard_specs:
        chunk = vectors[s:e]
        for cv in chunk:
            vec_to_shard[cv["vector_id"]] = fname
        payload = {
            "vector_index": {
                "campaign": "turtle-island-ca-ab-sk-mb-prairies-metis-master-litigation",
                "file_range": frange,
                "total_vectors": len(chunk),
                "last_updated": NOW_ISO,
                "status_policy": "NO_VERIFIED_WITHOUT_LOCAL_HASHED_ARTIFACT_AND_COUNSEL_SIGN_OFF",
                "vectors": chunk,
            }
        }
        out = VECTOR_DIR / fname
        out.write_text(
            yaml.safe_dump(payload, sort_keys=False, allow_unicode=True, width=120),
            encoding="utf-8",
            newline="\n",
        )
    print(f"Wrote {len(shard_specs)} YAML vector shards.")

    # 1. Master Chronological Vector Timeline (CSV + MD: Forward + Bill C-39 Retroactive Vein!)
    chron_fwd = sorted(vectors, key=lambda x: (x["year_start"], x["year_end"], x["vector_id"]))
    chron_rev = sorted(vectors, key=lambda x: (x["year_end"], x["year_start"], x["vector_id"]), reverse=True)

    tl_csv = KB_DIR / "Master_Chronological_Vector_Timeline.csv"
    with tl_csv.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow([
            "year_start", "year_end", "vector_id", "vector_name", "era", "category",
            "historical_date", "status", "source_artifact_id", "source_artifact_sha256",
            "supporting_artifact_ids", "linked_vector_count", "linked_vectors", "shard",
        ])
        for x in chron_fwd:
            w.writerow([
                x["year_start"], x["year_end"], x["vector_id"], x["vector_name"], x["era"],
                x["category"], x["historical_date"], x["status"], x.get("source_artifact_id") or "",
                x.get("source_artifact_hash") or "", ";".join(x.get("supporting_artifact_ids") or []),
                len(x["linked_vectors"]), ";".join(x["linked_vectors"]), vec_to_shard[x["vector_id"]],
            ])

    cap_linked = sum(1 for x in vectors if x["status"] == "PUBLIC_CAPTURE_UNAUTHENTICATED")
    edge_count = sum(len(x["linked_vectors"]) for x in vectors) // 2

    tl_md_lines = [
        "# Master Chronological Vector Timeline — Prairie Métis Litigation Nexus (1608–2026)",
        "",
        f"**Generated:** {TODAY} | **Total Vectors:** {len(vectors)} | **Shards:** {len(shard_specs)} | **Bidirectional Edges:** {edge_count}  ",
        f"**Status Breakdown:** `{cap_linked}` `PUBLIC_CAPTURE_UNAUTHENTICATED` · `{len(vectors)-cap_linked}` `PENDING_PRIMARY_SOURCE` · `0` `VERIFIED` (requires Phase H counsel sign-off)  ",
        "**Span:** 1608–2026 (**418 continuous years**)",
        "",
        "## Part I — Retroactive Spine: Bill C-39 (2026) Working Backward to 1608",
        "",
        "| End Year | Vector ID | Event / Instrument | Stratum | Status | Links |",
        "| :---: | :--- | :--- | :--- | :--- | :---: |",
    ]
    for x in chron_rev[:45]:
        tl_md_lines.append(
            f"| {x['year_end']} | `{x['vector_id']}` | {x['vector_name']} | {x['category']} | `{x['status']}` | {len(x['linked_vectors'])} |"
        )
    tl_md_lines.extend([
        "",
        "*(Top 45 most recent nodes shown in retroactive entry view; full 240-node forward chronology below and in CSV.)*",
        "",
        "## Part II — Full Forward Chronology (1608 → 2026)",
        "",
        "| Years | Vector ID | Event / Instrument | Era | Category | Status | Artifact SHA-256 | Linked Vectors |",
        "| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    for x in chron_fwd:
        yr = f"{x['year_start']}" if x["year_start"] == x["year_end"] else f"{x['year_start']}–{x['year_end']}"
        sha_s = f"`{x['source_artifact_hash'][:12]}…`" if x.get("source_artifact_hash") else "—"
        links_s = ", ".join(x["linked_vectors"][:6]) + ("…" if len(x["linked_vectors"]) > 6 else "")
        tl_md_lines.append(
            f"| {yr} | `{x['vector_id']}` | {x['vector_name']} | {x['era']} | {x['category']} | `{x['status']}` | {sha_s} | {links_s} |"
        )
    (KB_DIR / "Master_Chronological_Vector_Timeline.md").write_text("\n".join(tl_md_lines) + "\n", encoding="utf-8", newline="\n")

    # 2. Master Actor/Node Matrix (Tier 1 structured actors_implicated + Tier 2 sidecar)
    actor_map: dict[str, dict] = {}
    for x in vectors:
        for actor in x["actors_implicated"]:
            key = actor.strip()
            if not key:
                continue
            entry = actor_map.setdefault(
                key,
                {
                    "entity": key,
                    "category": classify_actor(key),
                    "detection_method": "structured-actor-field",
                    "traceability_tier": 1,
                    "mention_count": 0,
                    "vector_ids": [],
                    "years": [],
                    "eras": set(),
                    "categories": set(),
                    "repository_sources": [],
                    "relational_vector_ids": [],
                    "relational_vector_note": "",
                },
            )
            entry["mention_count"] += 1
            if x["vector_id"] not in entry["vector_ids"]:
                entry["vector_ids"].append(x["vector_id"])
            entry["years"].extend([x["year_start"], x["year_end"]])
            entry["eras"].add(x["era"])
            entry["categories"].add(x["category"])

    # Verify Tier-2 relational vector IDs exist
    tier2_out = []
    for t2 in TIER2_ENTITIES:
        bad = [r for r in t2["relational_vector_ids"] if r not in by_id]
        if bad:
            raise ValueError(f"Tier-2 entity {t2['entity']} has missing relational IDs: {bad}")
        tier2_out.append(t2)

    (KB_DIR / "actor_matrix_repository_documented_entities.yaml").write_text(
        yaml.safe_dump(
            {
                "title": "Tier-2 Repo-Documented Entities Sidecar — Prairie Metis Master Litigation",
                "generated": TODAY,
                "count": len(tier2_out),
                "integrity_note": "Real corporate/institutional successors and federal entities documented in repository analytical files; relational_vector_ids verified against corpus.",
                "entities": tier2_out,
            },
            sort_keys=False,
            allow_unicode=True,
            width=120,
        ),
        encoding="utf-8",
        newline="\n",
    )

    actor_rows = []
    for key, e in sorted(actor_map.items(), key=lambda kv: (-kv[1]["mention_count"], kv[0])):
        actor_rows.append({
            "entity": e["entity"],
            "category": e["category"],
            "detection_method": e["detection_method"],
            "traceability_tier": 1,
            "mention_count": e["mention_count"],
            "vector_count": len(e["vector_ids"]),
            "vector_ids": sorted(e["vector_ids"]),
            "first_year": min(e["years"]),
            "last_year": max(e["years"]),
            "eras": sorted(e["eras"]),
            "strata": sorted(e["categories"]),
            "repository_sources": [],
            "relational_vector_ids": [],
            "relational_vector_note": "",
        })

    # Write YAML & CSV
    (KB_DIR / "Master_Actor_Node_Matrix.yaml").write_text(
        yaml.safe_dump(
            {
                "actor_node_matrix": {
                    "title": "Master Actor/Node Matrix — Prairie Metis Master Litigation",
                    "generated": TODAY,
                    "corpus": {
                        "vectors": len(vectors),
                        "shards": len(shard_specs),
                        "year_span": "1608-2026",
                        "bidirectional_edges": edge_count,
                    },
                    "entity_count_tier1_prose": len(actor_rows),
                    "entity_count_tier2_repo_documented": len(tier2_out),
                    "entity_count": len(actor_rows) + len(tier2_out),
                    "tier2_registry": "actor_matrix_repository_documented_entities.yaml",
                    "integrity_note": (
                        "Tier-1 nodes derive strictly from structured vector records (actors_implicated). "
                        "Tier-2 nodes derive from repo-documented corporate/institutional successors with verified relational_vector_ids. "
                        "Inclusion is NOT an assertion of guilt or verified liability; every claim awaits Phase H counsel sign-off."
                    ),
                    "entities": actor_rows,
                }
            },
            sort_keys=False,
            allow_unicode=True,
            width=120,
        ),
        encoding="utf-8",
        newline="\n",
    )

    with (KB_DIR / "Master_Actor_Node_Matrix.csv").open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow([
            "entity", "category", "detection_method", "traceability_tier", "mention_count",
            "vector_count", "first_year", "last_year", "vector_ids", "eras", "repository_sources",
        ])
        for a in actor_rows:
            w.writerow([
                a["entity"], a["category"], a["detection_method"], a["traceability_tier"],
                a["mention_count"], a["vector_count"], a["first_year"], a["last_year"],
                ";".join(a["vector_ids"]), ";".join(a["eras"]), "",
            ])
        for t2 in tier2_out:
            w.writerow([
                t2["entity"], t2["category"], t2["detection_method"], 2, 0,
                len(t2["relational_vector_ids"]), "", "", ";".join(t2["relational_vector_ids"]),
                "", ";".join(t2["repository_sources"]),
            ])

    # Category counts & Dashboard
    cat_counts = collections.Counter(a["category"] for a in actor_rows)
    adash = [
        "# Master Actor/Node Matrix Dashboard — Prairie Métis Litigation Nexus",
        "",
        f"**Generated:** {TODAY} | **Tier-1 Entities:** {len(actor_rows)} | **Tier-2 Successor/Institutional Nodes:** {len(tier2_out)} | **Total Traceable Nodes:** {len(actor_rows) + len(tier2_out)}  ",
        "**Integrity Notice:** Inclusion records evidentiary relevance or institutional presence — NOT a judicial finding of liability or guilt. Phase H counsel verification required.",
        "",
        "## Entity Distribution by Category (Tier-1)",
        "",
        "| Category | Count |",
        "| :--- | ---: |",
    ]
    for cat, cnt in cat_counts.most_common():
        adash.append(f"| `{cat}` | {cnt} |")
    adash.extend([
        "",
        "## Top 50 Multi-Era Connected Actors & Institutions",
        "",
        "| Rank | Entity | Category | Vectors | Span | Sample Vector IDs |",
        "| :---: | :--- | :--- | :---: | :---: | :--- |",
    ])
    for i, a in enumerate(actor_rows[:50], 1):
        samp = ", ".join(a["vector_ids"][:6]) + ("…" if len(a["vector_ids"]) > 6 else "")
        adash.append(f"| {i} | {a['entity']} | `{a['category']}` | {a['vector_count']} | {a['first_year']}–{a['last_year']} | `{samp}` |")
    adash.extend([
        "",
        "## Tier-2 Corporate Successors & Modern Institutional Nodes (`actor_matrix_repository_documented_entities.yaml`)",
        "",
        "| Entity | Category | Relational Vectors | Note |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for t2 in tier2_out:
        adash.append(f"| {t2['entity']} | `{t2['category']}` | `{', '.join(t2['relational_vector_ids'])}` | {t2['relational_vector_note']} |")
    (KB_DIR / "Master_Actor_Node_Matrix_Dashboard.md").write_text("\n".join(adash) + "\n", encoding="utf-8", newline="\n")

    # 3. Master Crosswalk Matrix (CSV + MD + DOCX)
    mc_csv = KB_DIR / "Master_Crosswalk_Matrix.csv"
    mc_headers = [
        "vector_id", "vector_name", "year_start", "year_end", "era", "category",
        "actors_count", "follow_the_money", "beneficiaries_and_dispossessed",
        "source_families", "status", "source_artifact_id", "source_artifact_sha256",
        "supporting_artifact_ids", "evidentiary_hooks", "linked_vectors", "record_sha256",
    ]
    with mc_csv.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(mc_headers)
        for x in vectors:
            w.writerow([
                x["vector_id"], x["vector_name"], x["year_start"], x["year_end"], x["era"],
                x["category"], len(x["actors_implicated"]), x["follow_the_money"],
                x["beneficiaries_and_dispossessed"], ";".join(x["source_families"]),
                x["status"], x.get("source_artifact_id") or "", x.get("source_artifact_hash") or "",
                ";".join(x.get("supporting_artifact_ids") or []),
                x["evidentiary_hooks"], ";".join(x["linked_vectors"]), x["record_sha256"],
            ])

    era_counts = collections.Counter(x["era"] for x in vectors)
    str_counts = collections.Counter(x["category"] for x in vectors)
    mcd = [
        "# Master Crosswalk Dashboard — Prairie Métis Master Litigation (240 Vectors)",
        "",
        f"**Generated:** {TODAY} | **Vectors:** {len(vectors)} | **Bidirectional Edges:** {edge_count} | **Actors (Tier 1 + 2):** {len(actor_rows) + len(tier2_out)}  ",
        f"**Status:** `{cap_linked}` `PUBLIC_CAPTURE_UNAUTHENTICATED` · `{len(vectors)-cap_linked}` `PENDING_PRIMARY_SOURCE` · `0` `VERIFIED`  ",
        "**Restitution Pool:** `UNQUANTIFIED` (no fabricated damage totals)",
        "",
        "## Coverage by Era (1608–2026)",
        "",
        "| Era | Vectors |",
        "| :--- | ---: |",
    ]
    for era, cnt in sorted(era_counts.items()):
        mcd.append(f"| {era} | {cnt} |")
    mcd.extend(["", "## Coverage by Legal-Evidentiary Stratum", "", "| Category / Stratum | Vectors |", "| :--- | ---: |"])
    for cat, cnt in str_counts.most_common():
        mcd.append(f"| {cat} | {cnt} |")
    mcd.extend([
        "",
        "## Thematic Stratum Crosswalks (14 Modules × CSV + MD + DOCX)",
        "",
        "| Module | Vectors | CSV | MD | DOCX |",
        "| :--- | ---: | :--- | :--- | :--- |",
    ])

    # 4. Generate 14 Thematic Stratum Crosswalks (CSV + MD + DOCX)
    stratum_summary = []
    for slug, stitle, pred in STRATA:
        matched = [x for x in vectors if pred(x)]
        scsv = KB_DIR / f"Master_{slug}_Crosswalk_Matrix.csv"
        smd = KB_DIR / f"Master_{slug}_Crosswalk_Dashboard.md"
        sdocx = KB_DIR / f"Master_{slug}_Crosswalk_Dashboard.docx"

        with scsv.open("w", encoding="utf-8", newline="\n") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["vector_id", "years", "vector_name", "status", "actors", "follow_the_money", "motive_and_quid_pro_quo", "beneficiaries_and_dispossessed", "source_families", "linked_vectors"])
            for x in matched:
                yr = f"{x['year_start']}" if x["year_start"] == x["year_end"] else f"{x['year_start']}-{x['year_end']}"
                w.writerow([
                    x["vector_id"], yr, x["vector_name"], x["status"],
                    "; ".join(x["actors_implicated"]), x["follow_the_money"],
                    x["motive_and_quid_pro_quo"], x["beneficiaries_and_dispossessed"],
                    ";".join(x["source_families"]), ";".join(x["linked_vectors"]),
                ])

        lines = [
            f"# {stitle} — Stratum Crosswalk Dashboard",
            "",
            f"**Generated:** {TODAY} | **Matched Vectors:** {len(matched)} | **Status:** `DRAFT_FOR_COUNSEL_REVIEW`  ",
            "**Doctrine:** 10-point Vector/Node Construction Doctrine (multi-actor, follow-the-money, motive/quid-pro-quo, beneficiaries, timeline, bidirectional wiring).",
            "",
            "| Vector ID | Years | Event / Instrument | Status | Key Actors | Money / Instrument Trace | Linked |",
            "| :--- | :---: | :--- | :--- | :--- | :--- | :---: |",
        ]
        docx_rows = []
        for x in matched:
            yr = f"{x['year_start']}" if x["year_start"] == x["year_end"] else f"{x['year_start']}–{x['year_end']}"
            ak = ", ".join(x["actors_implicated"][:4]) + ("…" if len(x["actors_implicated"]) > 4 else "")
            fm = x["follow_the_money"].replace("|", "\\|")
            lines.append(f"| `{x['vector_id']}` | {yr} | {x['vector_name']} | `{x['status']}` | {ak} | {fm} | {len(x['linked_vectors'])} |")
            docx_rows.append([x["vector_id"], yr, x["vector_name"], x["status"], ak, x["follow_the_money"][:220]])
        smd.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        write_docx_table(
            sdocx,
            f"Stratum Crosswalk: {stitle}",
            f"Prairie Metis Master Litigation | Generated {TODAY} | {len(matched)} Vectors",
            ["Vector ID", "Years", "Event / Instrument", "Status", "Key Actors", "Follow the Money"],
            docx_rows,
            "All entries remain PENDING_PRIMARY_SOURCE or PUBLIC_CAPTURE_UNAUTHENTICATED until local custodial authentication and Phase H counsel review.",
        )
        mcd.append(f"| {stitle} | {len(matched)} | `{scsv.name}` | `{smd.name}` | `{sdocx.name}` |")
        stratum_summary.append((slug, stitle, len(matched)))

    (KB_DIR / "Master_Crosswalk_Dashboard.md").write_text("\n".join(mcd) + "\n", encoding="utf-8", newline="\n")
    write_docx_table(
        KB_DIR / "Master_Crosswalk_Dashboard.docx",
        "Master Crosswalk Dashboard — Prairie Metis Master Litigation",
        f"1608–2026 Continuum (418 Years) | {len(vectors)} Vectors | {len(actor_rows) + len(tier2_out)} Actors/Nodes | Generated {TODAY}",
        ["Vector ID", "Years", "Event / Instrument", "Stratum", "Status", "Follow the Money"],
        [[x["vector_id"], f"{x['year_start']}-{x['year_end']}", x["vector_name"], x["category"], x["status"], x["follow_the_money"][:180]] for x in vectors],
        "Restitution pool strictly UNQUANTIFIED. Zero fabricated citations or amounts. Phase H counsel sign-off required.",
    )

    # 5. Source Family Coverage Matrix (CSV + MD)
    fam_counts = collections.Counter()
    fam_vecs: dict[str, list[str]] = collections.defaultdict(list)
    for x in vectors:
        for sf in x["source_families"]:
            fam_counts[sf] += 1
            fam_vecs[sf].append(x["vector_id"])
    with (KB_DIR / "Source_Family_Coverage_Matrix.csv").open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["source_family", "vector_count", "single_family_gap_note", "sample_vector_ids"])
        for sf, cnt in fam_counts.most_common():
            w.writerow([sf, cnt, "Requires secondary-family corroboration or hashed PDF" if cnt < 10 else "Multi-era family", ";".join(fam_vecs[sf][:10])])

    single_fam = [x for x in vectors if len(x["source_families"]) < 2]
    sf_md = [
        "# Source-Family Coverage Matrix — Prairie Métis Master Litigation",
        "",
        f"**Generated:** {TODAY} | **Total Vectors:** {len(vectors)} | **Multi-Family Corroborated (≥2):** {len(vectors)-len(single_fam)} | **Single-Family (`PENDING` corroboration):** {len(single_fam)}",
        "",
        "| Source Family | Vectors | Sample IDs |",
        "| :--- | ---: | :--- |",
    ]
    for sf, cnt in fam_counts.most_common():
        sf_md.append(f"| `{sf}` | {cnt} | `{', '.join(fam_vecs[sf][:8])}` |")
    (KB_DIR / "Source_Family_Coverage_Matrix.md").write_text("\n".join(sf_md) + "\n", encoding="utf-8", newline="\n")

    # 6. Cross-Era Correlation Graph (Mermaid diagrams for Clusters A–E)
    ceg = """# Cross-Era Correlation Graph — Five Prairie Métis Actor Clusters (1608–2026)

> **Exemplar Equivalence:** Modeled directly on the Cuba repository's Kennedy–Lansky–Onassis cross-era vector cluster (`CUBA_BASELINE_STANDARD.md` §5).  
> **Status:** `DRAFT_FOR_COUNSEL_REVIEW` — Inclusion traces documented historical/institutional linkages, NOT unproven assertions of liability.

## Cluster E — The Omnibus Regulatory Fast-Track Axis (1670 → 2026)

```mermaid
flowchart LR
    HBC["1670 HBC Charter\n(MET-VEC-0010)"] --> RL["1868-70 Rupert's Land\n& Deed (£300k + 1/20)\n(MET-VEC-0044/45)"]
    RL --> MA["1870 Manitoba Act\nss. 31-32 Delay\n(MET-VEC-0001/53/58)"]
    MA --> DLA["1872 Dominion Lands Act\n(MET-VEC-0062)"]
    DLA --> CPR["1881 CPR Act\n$25M + 25M Acres\n(MET-VEC-0081/83)"]
    CPR --> CC21["1921 Criminal Code s. 20\n3-Yr Scrip Fraud Shield\n(MET-VEC-0133)"]
    CC21 --> NRTA["1930 NRTA Transfer\n(MET-VEC-0140)"]
    NRTA --> C38["2012 Bill C-38\nOmnibus Rollback\n(MET-VEC-0188)"]
    C38 --> C5["2025 Bill C-5\nBuilding Canada Act (20d)\n(MET-VEC-0226)"]
    C5 --> C39["2026 Bill C-39\nS.C. 2026, c. 36 (86d)\n(MET-VEC-0227..0235)"]
```

## Cluster A — HBC–Bank of Montreal–CPR–Scrip Syndicate Axis (1863–2026)

```mermaid
flowchart TD
    IFS["1863 International Financial Society\nBuyout £1.5M (MET-VEC-0042)"] --> DS["Donald A. Smith (Lord Strathcona)\nHBC Insider + Ottawa Agent (MET-VEC-0051)"]
    BMO["Bank of Montreal\nGeorge Stephen / R.B. Angus (MET-VEC-0078/79)"] --> CPR["1880-81 CPR Syndicate\n$25M + 25M Acres (MET-VEC-0081/83)"]
    DS --> CPR
    CPR --> CNWL["1882 Canada North-West Land Co.\n(MET-VEC-0084)"]
    CPR --> TROOPS["1885 Rapid CPR Troop Transport\n& Rescue Loan (MET-VEC-0087/92)"]
    BMO --> SCRIPBANK["1885-1905 Chartered Bank Scrip &\nMortgage Foreclosures (MET-VEC-0108)"]
    CPR --> CPKC["2023 CPKC Merger Successor\n(MET-VEC-0209 / Bill C-39 Pt. 2)"]
```

## Cluster B — Edmonton Scrip Fraud & 1921 Retroactive Immunity Axis (1880–1955)

```mermaid
flowchart LR
    OLIVER["1880-1911 Frank Oliver\nEdmonton Bulletin & Interior Minister\n(MET-VEC-0074/0124)"] --> T8["1899-1900 Treaty 8 Scrip\n(MET-VEC-0114)"]
    MS["1885-1910 McDougall & Secord\nScrip Brokerage (MET-VEC-0106)"] --> SEC["Apr 1921 R. v. Secord\nFlora Taylor Testimony (MET-VEC-0131)"]
    LOUG["Senator Sir James Lougheed\nInterior Minister / Lougheed & Bennett\n(MET-VEC-0123/0132)"] --> S20["June 4, 1921 S.C. 1921, c. 25, s. 20\n3-Yr Retroactive Limit (MET-VEC-0133)"]
    SEC --> S20
    S20 --> END["Collapse of Prosecution &\nTorrens Title Laundering\n(MET-VEC-0134..0136)"]
```

## Cluster C — Imperial-to-Ottawa Legal, Military & Policing Axis (1670–1955)
- `MET-VEC-0010` (1670 HBC Charter) → `MET-VEC-0028` (1803 Canada Jurisdiction Act) → `MET-VEC-0038` (1849 Sayer Trial) → `MET-VEC-0054/55` (1870 Wolseley & Reign of Terror) → `MET-VEC-0066` (1873 NWMP) → `MET-VEC-0085` (Lawrence Clarke) → `MET-VEC-0095/97/98/99` (Batoche, Riel Trial & Execution, Battleford 8 hangings) → `MET-VEC-0101` (Pass System) → `MET-VEC-0151` (RCMP surveillance of Brady/Norris).

## Cluster D — Church–School–Child Welfare Assimilation Axis (1818–2026)
- `MET-VEC-0035` (1818 St. Boniface Mission / Grey Nuns / Oblates) → `MET-VEC-0041` (1860 Île-à-la-Crosse Mission School) → `MET-VEC-0112` (1896–1909 St. Paul des Métis) → `MET-VEC-0150` (Michif suppression) → `MET-VEC-0153` (TB sanatoria) → `MET-VEC-0155/56` (Residential/Boarding Schools excluded from 2006 IRSSA) → `MET-VEC-0157` (Sixties Scoop excluded from 2018 Settlement) → `MET-VEC-0203` (2019 Day Schools exclusion) → `MET-VEC-0223/225` (2025–2026 Île-à-la-Crosse $92.14M Settlement!).
"""
    (KB_DIR / "Cross_Era_Correlation_Graph.md").write_text(ceg, encoding="utf-8", newline="\n")

    # 7. Honest Gaps & Archival Worklist (safe marker-bounded live-stats update; never clobbers curated prose)
    stats_block = build_auto_ledger_stats_block(ledger_summary, len(vectors), len(single_fam))
    gap_mode = update_honest_gaps_worklist(
        KB_DIR / "Honest_Gaps_and_Archival_Worklist.md",
        stats_block,
        len(single_fam),
        len(vectors),
    )
    print(f"Honest_Gaps_and_Archival_Worklist.md update mode: {gap_mode}")

    print(
        f"DONE: vectors={len(vectors)}, edges={edge_count}, tier1_actors={len(actor_rows)}, "
        f"tier2_actors={len(tier2_out)}, cap_linked={cap_linked}, strata={len(stratum_summary)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
