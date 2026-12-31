#!/usr/bin/env python3
"""
Build Pending Research, Missing Files & Provisional Reference Exhibits Hub
Mirrors both sister-repo conventions in [workspace-root]\\:
  1. 02_Discovery_and_Evidentiary/PENDING_RESEARCH_AND_OPEN_ITEMS/ (Cuba baseline)
     - 00_README_PENDING_AND_MISSING_EVIDENCE_HUB.md
     - PENDING_VECTORS_RESEARCH_WORKLIST.csv
     - OPEN_PORTAL_ERRORS_AND_BLOCKED_CAPTURES.csv
     - Provisional_Written_Reference_Exhibits/PROV_EXH_01..06_*.md
  2. 03_Evidentiary_Exhibits/Provisional_Written_Reference_Exhibits/ (mirror)
  3. TODO_PENDING_SOURCES/README.md (US_TURTLE_ISLAND_NATIVES sister-repo convention)

Doctrine: Zero fabrication; zero VERIFIED assertions; all text-only references
tagged REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT. Strict Unix LF.
"""
from __future__ import annotations

import csv
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
LEDGER = REPO / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
HUB = REPO / "02_Discovery_and_Evidentiary" / "PENDING_RESEARCH_AND_OPEN_ITEMS"
PROV_HUB = HUB / "Provisional_Written_Reference_Exhibits"
PROV_MIRROR = REPO / "03_Evidentiary_Exhibits" / "Provisional_Written_Reference_Exhibits"
TODO_ROOT = REPO / "TODO_PENDING_SOURCES"

NOW_ISO = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def map_prov_exhibit(vid: str) -> tuple[str, str, str]:
    if vid in {"MET-VEC-0013", "MET-VEC-0126", "MET-VEC-0127", "MET-VEC-0128", "MET-VEC-0147", "MET-VEC-0151", "MET-VEC-0154"}:
        return (
            "P1",
            "PROV_EXH_05_HISTORIC_1686_1960_REGIONAL_AND_SURVEILLANCE_ARCHIVES_REFERENCE.md",
            "LAC RG 10/15/18, PAA/PAS/PAM municipal & game archives, RCMP ATIP",
        )
    return (
        "P1",
        "PROV_EXH_06_MODERN_1960_2024_HYDRO_OILSANDS_PIPELINES_AND_URANIUM_REFERENCE.md",
        "CER/IAAC/AEU/MB Clean Environment/ECCC/SEDAR+ public registries & ATIA/FOIP",
    )


PROV_EXHIBITS: dict[str, str] = {
    "PROV_EXH_01_DOMINION_LANDS_ACT_1872_35_VICT_C23_REFERENCE.md": """# PROV_EXH_01 — *Dominion Lands Act, 1872* (`35 Vict., c. 23`) Full Verbatim Scan Reference

**Status:** `REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT`  
**Generated (UTC):** `__NOW__`  
**Related Vectors:** `MET-VEC-0062` (1872 *Dominion Lands Act*), `MET-VEC-0076` (1879 Consolidation), `MET-VEC-0048` (1869 Survey Blockade)

## 1. Missing Primary Artifact & External Access Barrier
- **Target:** Full verbatim statutory volume scan of *An Act respecting the Public Lands of the Dominion*, `S.C. 1872 (35 Vict.), c. 23` (or *The Dominion Lands Acts: Consolidated for Office Reference, May 1876*).
- **Observed Barrier:** `canadiana.ca` returned `HTTP 503` (browser `agent-tab-29`); `archive.org` identifier probes (`actsofparl1872v01cana`, `dominionlandsact00canauoft`) returned empty metadata; `primarydocuments.ca` returned `HTTP 404` (`MET-GAP-015`).

## 2. Already-Hashed Corroborating Primary Evidence in `Immutable_Ledger/`
- `MET-TXT-027` — *Narrative of a journey to Manitoba: Together with an abstract of the Dominion Lands Act* (1873 IA OCR)
- `MET-TXT-030` — *Dominion lands in Manitoba and N.-W. Territories open for sale and homestead entry* (1876 Notice, IA OCR)
- `MET-TXT-028` — *Dominion Lands Regulations* (1890, IA OCR)
- `MET-TXT-058` — Confidential Dept. of the Interior / Donald A. Smith correspondence on HBC lands & Dominion Lands (June 29, 1877, IA OCR)
- `MET-TXT-059` — *A Short History of the Surveys Performed Under the Dominion Lands System, 1869 to 1889* (Sessional Papers No. 13, 1892, IA OCR)
- `MET-GAP-057` — *Deed of Surrender, 1869* (Schedule C) & `MET-GAP-011` — *Manitoba Act, 1870*

## 3. Manual / Archival Retrieval Path
1. Retry Canadiana Heritage / Library and Archives Canada (*Statutes of Canada*, 1872, `35 Vict., c. 23`) once `HTTP 503` clears.
2. Alternate institutional sources: HeinOnline *Statutes of Canada* or Google Books (*Consolidated for Office Reference, May 1876*).
3. Once acquired, drop raw PDF in `03_Evidentiary_Exhibits/Immutable_Ledger/` with `.meta.json` (`PUBLIC_CAPTURE_UNAUTHENTICATED`), add to `.antigravity/datasets/vector_artifact_bindings.yaml`, and re-run `build_corpus_matrices.py`.
""",
    "PROV_EXH_02_R_V_SECORD_1921_AND_LAC_RG13_RG15_SCRIP_FILES_REFERENCE.md": """# PROV_EXH_02 — *R. v. Richard Secord* (1921) Transcript & Certified `LAC RG 13 / RG 15` Scrip Files Reference

**Status:** `REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT`  
**Generated (UTC):** `__NOW__`  
**Related Vectors:** `MET-VEC-0124`–`0125`, `MET-VEC-0129`, `MET-VEC-0131`–`0136` (*Criminal Code* `S.C. 1921, c. 25, s. 20` & scrip prosecutions)

## 1. Missing Primary / Certified Archival Items (Physical Holdings Only)
1. ***R. v. Richard Henry Secord* (Edmonton preliminary inquiry, April 5, 1921):** Original court transcript & exhibits (Flora Taylor testimony re Elizabeth Hislop impersonation under `Criminal Code` s. 467, `$5,000` bail, July 21, 1921 stay/withdrawal). **Holding:** Provincial Archives of Alberta (PAA), Edmonton Judicial District records.
2. **`LAC RG 13, Vol. 2170, File 1853`:** October 14, 1921 Department of Justice opinion regarding half-breed scrip prosecutions and `s. 1140(1)(a)(iv)`. **Holding:** Library and Archives Canada (LAC), Ottawa.
3. **`LAC RG 15, File 315770, Liber 151, Folio 165`:** 37 Lac La Biche scrip assignments (`8,880 acres` total per MNA/RCMR citation). **Holding:** Library and Archives Canada (LAC), Ottawa (also check Canadiana `C-149xx` microfilm series).

## 2. Already-Hashed Corroborating Primary Evidence in `Immutable_Ledger/`
- `MET-GAP-060` — *Acts of the Parliament of Canada, 1921* (420-pp scanned PDF; visually verified **p. 121 `[Assented to 4th June, 1921.]`** and **p. 128 `c. 25, s. 20`** adding `s. 1140(1)(a)(iv)` 3-year scrip bar)
- `MET-TXT-016` — *Statutes of Canada, 1921* Vol. 1 OCR
- `MET-GAP-043` & `MET-GAP-050` — Senate APPA 41-1 Issue 25 HTML + 44-pp official PDF (`Secord=17`, `Flora Taylor=4`, `s. 1140=12`, Bill 138, Bill 54)
- `MET-GAP-044` — MNA / RCMR *Scrip Booklet* (2018, 28 pp — explicitly pin-citing `RG13 Vol. 2170 file 1853` & `RG15 File 315770`)
- `MET-GAP-045` — Zachary Davis UAlberta RCMR Scrip Presentation PDF (62 pp, `62.62 MB`, Wayback `2024-07-12`; **GRA notice:** >50 MB GitHub warning, <100 MB cap)
- `MET-GAP-051` & `MET-GAP-111` — Frank J. Tough (2013), *"Full Circle"* (*JAED* & Érudit PDFs)
- `MET-TXT-031` & `MET-TXT-032` — 1886 & 1888 North-West Half-Breed Scrip Commission Reports

## 3. Manual / ATIA / Archival Retrieval Path
- File certified reproduction requests with **Provincial Archives of Alberta** (Edmonton judicial files, 1921) and **LAC ATIP/Reproductions** citing `RG 13, Vol. 2170, file 1853` and `RG 15, File 315770, Liber 151, Folio 165`. See `02_Discovery_and_Evidentiary/ATIA_and_Provincial_FOIP_Request_Schedules.md`.
""",
    "PROV_EXH_03_CORPORATE_CHURCH_NON_PUBLIC_LEDGERS_HBCA_BMO_CPKC_OBLATE_REFERENCE.md": """# PROV_EXH_03 — Non-Public Corporate & Diocesan Ledgers (HBCA / BMO / CPKC / Oblate) Reference

**Status:** `REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT`  
**Generated (UTC):** `__NOW__`  
**Related Vectors:** `MET-VEC-0010`–`0045`, `0080`–`0089`, `0100`–`0115`, `0155`–`0162`

## 1. Missing Non-Public Primary Records (Subpoena / Private-Archive Access Required)
- **Hudson's Bay Company Archives (HBCA, Archives of Manitoba):** Post account books, country-wife/debt ledgers, land-department sales registers (post-1869 1/20th Fertile Belt reserves & townsites).
- **Bank of Montreal (BMO) Corporate Archives:** Syndicate credit facilities, collateral/shareholder ledgers for Donald A. Smith, George Stephen, R.B. Angus, and CPR land-grant monetization.
- **Canadian Pacific (CPKC) Archives:** Internal land-grant pricing, tax-exemption, and Métis/settler displacement correspondence (post-1881 charter).
- **Oblates of Mary Immaculate (O.M.I.) / Grey Nuns / Diocesan Archives:** Boarding-school admission/funding/discipline ledgers outside the *Île-à-la-Crosse* court-filed expert report (`MET-GAP-041`).

## 2. Already-Hashed Corroborating Public Primary Evidence in `Immutable_Ledger/`
- `MET-TXT-013`, `MET-TXT-014`, `MET-GAP-027` (1670 HBC Royal Charter ×3) & `MET-GAP-057` (1869 *Deed of Surrender*)
- `MET-TXT-019` (1863 *International Financial Society* HBC stock issue), `MET-TXT-020` (1857 UK HBC Select Committee, 2.82 MB), `MET-TXT-021` (1849 HBC), `MET-TXT-058` (1877 Confidential Interior/Smith HBC lands letter)
- `MET-TXT-017` (1881 *CPR Contract & Act*), `MET-TXT-018` (1882 *CPR Royal Commission Vol. I*, 3.56 MB), `MET-TXT-037` (1873 *Pacific Scandal RC*)
- `MET-TXT-025` (*BMO Centenary 1817–1917*), `MET-TXT-026` (*Lord Strathcona*, 1914)
- `MET-TXT-022` (*Mission de Saint-Albert*, 1919), `MET-TXT-023`/`024` (Mgr Taché 1887/1888)
- `MET-GAP-033`–`036`, `040`–`042` (*Île-à-la-Crosse* SKQB court suite, 7 PDFs) & `MET-GAP-068` (TRC Vol. 3 PDF, 97 pp)

## 3. Retrieval Path
- Track institutional access requests and civil production demands via `02_Discovery_and_Evidentiary/Master_Archival_Production_and_Subpoena_Schedule.md`.
""",
    "PROV_EXH_04_MODERN_PROVINCIAL_STATUTES_AND_OICS_AB_TMX_REFERENCE.md": """# PROV_EXH_04 — Official Statutory PDFs, Orders in Council & Blocked-Portal Notes Reference

**Status:** `REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT`  
**Generated (UTC):** `__NOW__`  
**Related Vectors:** `MET-VEC-0202` (TMX `P.C. 2019-0820`), `MET-VEC-0217` (*Saskatchewan First Act* / *Alberta Sovereignty Act*), `MET-VEC-0181` (*R. v. Goodon*)

## 1. Specific Open Official-Copy Gaps
1. ***Alberta Sovereignty Within a United Canada Act*, `S.A. 2022, c. A-33.8` (Official King's Printer PDF):** `kings-printer.alberta.ca/documents/Acts/A33P8.pdf` returned `HTTP 403`. Official Alberta.ca overview captured (`MET-GAP-162`, `48,844 B`); full enacted statutory PDF pending manual download.
2. **Trans Mountain Expansion Project (TMX) — Official *Canada Gazette* Publication:** **CLOSED in Phase F-9** via **`MET-GAP-172`** (`https://gazette.gc.ca/rp-pr/p1/2019/2019-06-22/html/sup1-eng.html`, `180,257 B`, `7e7a10c0655a4625…`, *Canada Gazette* Part I, Vol. 153, No. 25, June 22, 2019 — Certificate `OC-65`, `P.C. 2019-820`, and amending orders `AO-004-OC-49`, `AO-005-OC-2`, `AO-002-OC-49`, `AO-003-OC-2`) + `MET-GAP-165` (Index) + `MET-GAP-163` (secondary mirror). Standalone `orders-in-council.canada.ca` PDF attachment ID lookup remains optional (initial `attach=38162` returned `P.C. 2019-0834`, safely relocated to `[scratch]\\metis_f8_wrong_oic_relocation_20261230_062249`).
3. **CanLII `R. v. Goodon, 2008 MBPC 59` (`agent-tab-27`):** Still behind DataDome human-verification challenge on `canlii.org` (**not bypassed**). **However, full 27-page judgment PDF is ALREADY captured from non-CanLII mirror `caid.ca` (`MET-GAP-157`, `77,735 B`, SHA-256 `8f12fd73db90dd34…`, judgment delivered Jan 8, 2009 — date corrected in `MET-VEC-0181`)!**
4. **CanLII `R. v. Hirsekorn, 2013 ABCA 242` (`agent-tab-26`):** Loaded cleanly inline (`179,574 B`) in browser session, not saved to disk. Full 27-page PDF with all parallel citations is **already captured** in `MET-GAP-099` (`289,107 B`, `62478d5ac2fbef69…`, July 4, 2013).
5. **Large-File Notice (`MET-GAP-045`):** `MET-GAP-045_UAlberta_RCMR_Davis_Scrip_Presentation_Wayback.pdf` is `62.62 MB` (exceeds GitHub's 50 MB warning; under 100 MB hard cap).

## 2. Already-Hashed Official Statutes Captured in Phase F-8
- `MET-GAP-161` — *The Saskatchewan First Act*, `S.S. 2023, c. 9` (10-pp PDF)
- `MET-GAP-160` & `MET-GAP-164` — *Jobs and Growth Act, 2012* (`Bill C-45`, `S.C. 2012, c. 31`, Royal Assent HTML + 430-pp official Parliament of Canada PDF)
- `MET-GAP-158` & `MET-GAP-159` — Official RCAANC *Treaty No. 5* (1875 & Adhesions) & *Treaty No. 11* (1921)
""",
    "PROV_EXH_05_HISTORIC_1686_1960_REGIONAL_AND_SURVEILLANCE_ARCHIVES_REFERENCE.md": """# PROV_EXH_05 — Historic Regional, Municipal, Game-Law & RCMP Surveillance Gaps (1686–1960)

**Status:** `REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT`  
**Generated (UTC):** `__NOW__`  
**Covered `PENDING_PRIMARY_SOURCE` Vectors (`6`):** `MET-VEC-0013`, `0126`, `0127`, `0128`, `0147`, `0151`

| Vector ID | Years | Missing Primary Evidence Target | Recommended Archive / Retrieval Path |
| :--- | :---: | :--- | :--- |
| `MET-VEC-0013` | 1686–1697 | Primary Treaty of Ryswick (1697) Art. VII–VIII & Iberville Hudson Bay dispatches | Yale Avalon / Gallica / UK National Archives (`CO 134`) / LAC `MG 1` |
| `MET-VEC-0126` | 1910–1921 | Municipal tax-sale forfeiture rolls showing loss of residual Métis river lots | Provincial Archives of Manitoba / Saskatchewan / Alberta municipal assessment & land-titles rolls |
| `MET-VEC-0127` | 1911–1921 | Early northern Alberta oil, coal & timber leases (Turner Valley / Athabasca) | `LAC RG 15` Dominion Lands petroleum/natural-gas leasebooks & Alberta Energy archives |
| `MET-VEC-0128` | 1890–1920 | Early provincial game ordinances & trapping-licence enforcement logs | *Statutes of Manitoba / NWT / AB / SK* (pre-1920) & provincial wildlife branch reports |
| `MET-VEC-0147` | 1945–1960 | Postwar highway paving & road-allowance eviction/clearance orders | Saskatchewan Dept. of Highways / Manitoba Public Works files (PAS / PAM) |
| `MET-VEC-0151` | 1930s–1950s | RCMP surveillance files on Métis organizers James Brady & Malcolm Norris | **LAC `RG 18` / `RG 146` ATIP requests** (RCMP Security Service historical files) |

*Note: `MET-VEC-0154` (agricultural mechanization/labour census) **CLOSED in Phase F-9** via `MET-TXT-064` (DBS Census of the Prairie Provinces, 1946, IA OCR).*
""",
    "PROV_EXH_06_MODERN_1960_2024_HYDRO_OILSANDS_PIPELINES_AND_URANIUM_REFERENCE.md": """# PROV_EXH_06 — Modern Resource, Hydro, Pipeline, Uranium & Fiscal Gaps (1960–2024)

**Status:** `REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT`  
**Generated (UTC):** `__NOW__`  
**Covered `PENDING_PRIMARY_SOURCE` Vectors (`10`):** `MET-VEC-0164`, `0175`, `0193`, `0194`, `0195`, `0196`, `0209`, `0210`, `0211`, `0213`

| Vector ID | Years | Missing Primary Evidence Target | Recommended Public Registry / FOIA Path |
| :--- | :---: | :--- | :--- |
| `MET-VEC-0164` | 1967–1980 | Suncor/GCOS & Syncrude consortium leases, royalties & environmental approvals | Alberta Energy Regulator (AER) historical filings & PAA |
| `MET-VEC-0175` | 1999–2002 | Alliance Pipeline / Enbridge Expansion NEB certificates & hearing records | Canada Energy Regulator (`REGDOCS`) archive |
| `MET-VEC-0193` | 2011–2016 | Manitoba Hydro Keeyask & Bipole III EIS & PUB/litigation records | Manitoba Clean Environment Commission & MB Court of King's Bench dockets |
| `MET-VEC-0194` | 2012–2016 | Federal funding cutbacks to Métis health/research programs (CAP/NAHO) | **ATIA** to CIRNAC/ISC/Health Canada (Public Accounts 2011–2017) |
| `MET-VEC-0195` | 2014–2016 | MN-S federal funding suspension & governance correspondence | **ATIA** to AANDC/INAC & Federal Court dockets |
| `MET-VEC-0196` | 2015–2016 | IACHR Canada Indigenous-rights monitoring reports / thematic hearings | OAS/IACHR official library (`oas.org/en/iachr`, HTTP 403 automated) |
| `MET-VEC-0209` | 2020–2024 | CN / CPKC merger & Prairie freight corridor filings | U.S. STB / Canadian Transportation Agency / SEDAR+ |
| `MET-VEC-0210` | 2016–2024 | Athabasca oil-sands tailings seepage reports (incl. Imperial Kearl 2022–2023) | AER Environmental Protection Orders & ECCC releases |
| `MET-VEC-0211` | 2016–2024 | Manitoba Hydro, SaskPower & provincial grid/mining transmission filings | MB PUB / SK Env. Impact Assessment Registry |
| `MET-VEC-0213` | 2020–2024 | Silica sand, lithium, potash & oil-sands lease disputes (MB/SK/AB) | Provincial mineral-disposition portals & MB Clean Environment (Sio Silica) |

*Note: Phase F-9 linked primary/official portals for `MET-VEC-0163` (`MET-GAP-168`, Hydro history — original 1977 NFA PDF still open), `MET-VEC-0191` (`MET-GAP-170` CER Line 3 + `MET-TXT-066` CRS Keystone XL), `MET-VEC-0214` (`MET-GAP-171` CNSC uranium portal), and `MET-VEC-0215` (`MET-GAP-167` PBO Supp. Estimates (A) 2024–25). All aggregate damages remain strictly **`UNQUANTIFIED`**.*
""",
}


def main() -> int:
    for d in (HUB, PROV_HUB, PROV_MIRROR, TODO_ROOT):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Load live vector index
    pending_rows = []
    status_counts: dict[str, int] = {}
    for vp in sorted((REPO / ".antigravity" / "knowledge" / "vector-index").glob("vectors-*.yaml")):
        for v in yaml.safe_load(vp.read_text(encoding="utf-8"))["vector_index"]["vectors"]:
            st = v.get("verification_status") or v.get("status") or "UNKNOWN"
            status_counts[st] = status_counts.get(st, 0) + 1
            if st == "PENDING_PRIMARY_SOURCE":
                prio, pex, target = map_prov_exhibit(v["vector_id"])
                pending_rows.append({
                    "priority": prio,
                    "vector_id": v["vector_id"],
                    "year_start": v.get("year_start", ""),
                    "year_end": v.get("year_end", ""),
                    "era": v.get("era", ""),
                    "vector_name": v.get("vector_name", ""),
                    "citation_lead": v.get("primary_source", ""),
                    "archive_target": target,
                    "provisional_exhibit": pex,
                    "status": st,
                })

    pending_rows.sort(key=lambda r: (r["priority"], int(r["year_start"] or 0), r["vector_id"]))

    # 2. Write PENDING_VECTORS_RESEARCH_WORKLIST.csv
    wcsv = HUB / "PENDING_VECTORS_RESEARCH_WORKLIST.csv"
    with wcsv.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=list(pending_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(pending_rows)

    # 3. Write OPEN_PORTAL_ERRORS_AND_BLOCKED_CAPTURES.csv (23 failed receipts + manual/external blocks)
    err_rows = []
    for fp in sorted(LEDGER.glob("*_FAILED.meta.json")):
        m = json.loads(fp.read_text(encoding="utf-8"))
        err_rows.append({
            "item_id": m.get("source_id") or m.get("artifact_id") or fp.stem,
            "category": "HISTORICAL_FAILED_RECEIPT",
            "url_or_location": m.get("url") or m.get("source_url") or "",
            "error_or_barrier": (m.get("error") or m.get("status") or m.get("http_status") or "CAPTURE_FAILED"),
            "resolution_status": "SEE_PHASE_F6_F7_F8_LOGS_OR_PROV_EXH",
            "provisional_exhibit": "03_Evidentiary_Exhibits/PHASE_F6_ZERO_SKIP_AUDIT_LOG.md",
            "sidecar_receipt": fp.name,
        })

    manual_blocks = [
        ("EXT-GAP-001", "HTTP_503_PORTAL", "https://www.canadiana.ca/", "HTTP 503 on browser tab agent-tab-29 (1872 Dominion Lands Act scan)", "OPEN_RETRY_OR_HEINONLINE", "PROV_EXH_01_DOMINION_LANDS_ACT_1872_35_VICT_C23_REFERENCE.md", "N/A"),
        ("EXT-GAP-002", "PHYSICAL_ARCHIVE", "Provincial Archives of Alberta (Edmonton)", "R. v. Richard Secord (1921) preliminary inquiry transcript (physical)", "OPEN_ARCHIVAL_REQUEST", "PROV_EXH_02_R_V_SECORD_1921_AND_LAC_RG13_RG15_SCRIP_FILES_REFERENCE.md", "N/A"),
        ("EXT-GAP-003", "PHYSICAL_ARCHIVE", "Library and Archives Canada (Ottawa)", "RG 13, Vol. 2170, file 1853 (Oct 14, 1921 DOJ scrip opinion)", "OPEN_LAC_ATIP_REPRO", "PROV_EXH_02_R_V_SECORD_1921_AND_LAC_RG13_RG15_SCRIP_FILES_REFERENCE.md", "N/A"),
        ("EXT-GAP-004", "PHYSICAL_ARCHIVE", "Library and Archives Canada (Ottawa)", "RG 15, File 315770, Liber 151, Folio 165 (37 Lac La Biche assignments / 8,880 acres)", "OPEN_LAC_ATIP_REPRO", "PROV_EXH_02_R_V_SECORD_1921_AND_LAC_RG13_RG15_SCRIP_FILES_REFERENCE.md", "N/A"),
        ("EXT-GAP-005", "NON_PUBLIC_LEDGER", "HBCA / BMO / CPKC / Oblate & Diocesan Archives", "Internal corporate, loan, land-sale & school admission ledgers", "OPEN_SUBPOENA_OR_ACCESS", "PROV_EXH_03_CORPORATE_CHURCH_NON_PUBLIC_LEDGERS_HBCA_BMO_CPKC_OBLATE_REFERENCE.md", "N/A"),
        ("EXT-GAP-006", "HTTP_403_PORTAL", "https://kings-printer.alberta.ca/documents/Acts/A33P8.pdf", "HTTP 403 Forbidden (Alberta Sovereignty Act official PDF; overview captured as MET-GAP-162)", "OPEN_MANUAL_BROWSER_SAVE", "PROV_EXH_04_MODERN_PROVINCIAL_STATUTES_AND_OICS_AB_TMX_REFERENCE.md", "N/A"),
        ("EXT-GAP-007", "OFFICIAL_GAZETTE_CLOSED", "https://gazette.gc.ca/rp-pr/p1/2019/2019-06-22/html/sup1-eng.html", "TMX P.C. 2019-820 / OC-65 official Canada Gazette Part I (Vol. 153, No. 25) CAPTURED as MET-GAP-172 (180,257 B); prior wrong attach=38162 relocated to [scratch]\\", "CLOSED_BY_MET-GAP-172", "PROV_EXH_04_MODERN_PROVINCIAL_STATUTES_AND_OICS_AB_TMX_REFERENCE.md", "N/A"),
        ("EXT-GAP-008", "CAPTCHA_GATED_ALT_CAPTURED", "https://www.canlii.org/en/mb/mbpc/doc/2008/2008mbpc59/2008mbpc59.html", "DataDome CAPTCHA on agent-tab-27 (not bypassed); FULL 27-pp PDF captured from caid.ca as MET-GAP-157", "COVERED_BY_ALT_MET-GAP-157", "PROV_EXH_04_MODERN_PROVINCIAL_STATUTES_AND_OICS_AB_TMX_REFERENCE.md", "N/A"),
        ("EXT-GAP-009", "INLINE_PDF_ALT_CAPTURED", "https://www.canlii.org/en/ab/abca/doc/2013/2013abca242/2013abca242.pdf", "Opened inline in agent-tab-26 (179,574 B), not saved; FULL 27-pp PDF already hashed as MET-GAP-099", "COVERED_BY_ALT_MET-GAP-099", "PROV_EXH_04_MODERN_PROVINCIAL_STATUTES_AND_OICS_AB_TMX_REFERENCE.md", "N/A"),
        ("EXT-GAP-010", "GITHUB_SIZE_WARNING", "Immutable_Ledger/MET-GAP-045_UAlberta_RCMR_Davis_Scrip_Presentation_Wayback.pdf", "62.62 MB (>50 MB GitHub warning, <100 MB hard cap) — flag for GRA before push", "INFO_FOR_GRA_COMMIT", "PROV_EXH_04_MODERN_PROVINCIAL_STATUTES_AND_OICS_AB_TMX_REFERENCE.md", "N/A"),
    ]
    for tup in manual_blocks:
        err_rows.append(dict(zip(
            ["item_id", "category", "url_or_location", "error_or_barrier", "resolution_status", "provisional_exhibit", "sidecar_receipt"],
            tup,
        )))

    ecsv = HUB / "OPEN_PORTAL_ERRORS_AND_BLOCKED_CAPTURES.csv"
    with ecsv.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=list(err_rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(err_rows)

    # 4. Write Provisional Written Reference Exhibits (hub + mirror)
    for fn, body in PROV_EXHIBITS.items():
        rendered = body.replace("__NOW__", NOW_ISO)
        (PROV_HUB / fn).write_text(rendered, encoding="utf-8", newline="\n")
        (PROV_MIRROR / fn).write_text(rendered, encoding="utf-8", newline="\n")

    # 5. Write Cuba-baseline 00_README_PENDING_AND_MISSING_EVIDENCE_HUB.md
    hub_md = [
        "# PENDING RESEARCH, MISSING PRIMARY FILES & ACCESS-ERROR HUB",
        "",
        f"**Updated:** `{NOW_ISO}`  ",
        f"**Open `PENDING_PRIMARY_SOURCE` Vectors:** **`{len(pending_rows)}`** (of `240` total; **`{status_counts.get('PUBLIC_CAPTURE_UNAUTHENTICATED', 0)}`** `PUBLIC_CAPTURE_UNAUTHENTICATED`, **`0`** `VERIFIED`)  ",
        f"**Written Provisional Reference Exhibits:** **`{len(PROV_EXHIBITS)}`** (`PROV_EXH_01` – `PROV_EXH_06`, mirrored in `../../03_Evidentiary_Exhibits/Provisional_Written_Reference_Exhibits/`)  ",
        f"**Historical `*_FAILED.meta.json` Receipts + Open External Blocks:** `{len(err_rows)}` (`{len(err_rows) - len(manual_blocks)}` receipts + `{len(manual_blocks)}` external/manual/size entries)  ",
        "**Root Sister-Repo Mirror:** [`../../TODO_PENDING_SOURCES/README.md`](../../TODO_PENDING_SOURCES/README.md)",
        "",
        "> **How to use this folder:** Every blocked portal (`HTTP 403/503`/CAPTCHA), physical archive holding, non-public corporate/diocesan ledger, and remaining `PENDING_PRIMARY_SOURCE` vector is documented here with text-only provenance references (`REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT`), existing locally hashed corroboration, and exact retrieval instructions. Zero fabricated citations or quantities; zero `VERIFIED` assertions.",
        "",
        "---",
        "",
        "## 1. Folder Inventory",
        "",
        "| File | Purpose |",
        "| :--- | :--- |",
        "| [`PENDING_VECTORS_RESEARCH_WORKLIST.csv`](PENDING_VECTORS_RESEARCH_WORKLIST.csv) | All **" + str(len(pending_rows)) + "** remaining `PENDING_PRIMARY_SOURCE` vectors with citation leads, archive targets, and mapped provisional exhibit. |",
        "| [`OPEN_PORTAL_ERRORS_AND_BLOCKED_CAPTURES.csv`](OPEN_PORTAL_ERRORS_AND_BLOCKED_CAPTURES.csv) | All 23 historical `*_FAILED.meta.json` receipts plus 10 current external/manual/physical/size notes (incl. `MET-GAP-045` `62.62 MB` GRA notice). |",
        "| [`Provisional_Written_Reference_Exhibits/`](Provisional_Written_Reference_Exhibits/) | 6 formal written reference dossiers (`PROV_EXH_01`–`06`), mirrored in `03_Evidentiary_Exhibits/Provisional_Written_Reference_Exhibits/`. |",
        "",
        "---",
        "",
        "## 2. Written Provisional Evidence Reference Dossiers (`PROV_EXH_01` – `PROV_EXH_06`)",
        "",
        "| Exhibit | Missing / Gated Item(s) Covered | Primary Barrier |",
        "| :--- | :--- | :--- |",
        "| [`PROV_EXH_01`](Provisional_Written_Reference_Exhibits/PROV_EXH_01_DOMINION_LANDS_ACT_1872_35_VICT_C23_REFERENCE.md) | *Dominion Lands Act, 1872* (`35 Vict., c. 23`) verbatim statutory scan | `HTTP 503` (`canadiana.ca`) |",
        "| [`PROV_EXH_02`](Provisional_Written_Reference_Exhibits/PROV_EXH_02_R_V_SECORD_1921_AND_LAC_RG13_RG15_SCRIP_FILES_REFERENCE.md) | *R. v. Secord* (1921) PAA transcript, `LAC RG13 Vol. 2170 file 1853`, `LAC RG15 File 315770 Liber 151 Folio 165` | Physical Archive / ATIP |",
        "| [`PROV_EXH_03`](Provisional_Written_Reference_Exhibits/PROV_EXH_03_CORPORATE_CHURCH_NON_PUBLIC_LEDGERS_HBCA_BMO_CPKC_OBLATE_REFERENCE.md) | Non-public HBCA, BMO, CPKC, Oblate & Diocesan internal ledgers | Private Archive / Subpoena |",
        "| [`PROV_EXH_04`](Provisional_Written_Reference_Exhibits/PROV_EXH_04_MODERN_PROVINCIAL_STATUTES_AND_OICS_AB_TMX_REFERENCE.md) | *Alberta Sovereignty Act* PDF (`403`), TMX `P.C. 2019-0820` official OIC, CanLII *Goodon*/*Hirsekorn* notes (`MET-GAP-157`/`099` captured!), `MET-GAP-045` `62.62 MB` notice | `HTTP 403` / CAPTCHA / Size |",
        "| [`PROV_EXH_05`](Provisional_Written_Reference_Exhibits/PROV_EXH_05_HISTORIC_1686_1960_REGIONAL_AND_SURVEILLANCE_ARCHIVES_REFERENCE.md) | 6 historic `PENDING_PRIMARY_SOURCE` vectors (`1686–1960`: Hudson Bay wars, tax-sales, early oil/game, road allowances, RCMP surveillance) | Archival / ATIP |",
        "| [`PROV_EXH_06`](Provisional_Written_Reference_Exhibits/PROV_EXH_06_MODERN_1960_2024_HYDRO_OILSANDS_PIPELINES_AND_URANIUM_REFERENCE.md) | 10 modern `PENDING_PRIMARY_SOURCE` vectors (`1960–2024`: oil sands, Alliance pipeline, Keeyask/Bipole III, tailings, silica/lithium/potash, federal cuts, MN-S, IACHR, CN/CPKC) | Regulatory / ATIA |",
        "",
    ]
    (HUB / "00_README_PENDING_AND_MISSING_EVIDENCE_HUB.md").write_text("\n".join(hub_md), encoding="utf-8", newline="\n")

    # 6. Write sister-repo root TODO_PENDING_SOURCES/README.md
    todo_md = [
        "# Pending Primary Sources — turtle-island-ca-ab-sk-mb-prairies-metis-master-litigation",
        "",
        f"> Volunteer research & archival capture queue (updated `{NOW_ISO}`). Mirrors the `TODO_PENDING_SOURCES/` convention used across `US_TURTLE_ISLAND_NATIVES` sister repositories and cross-links to the full Cuba-baseline hub in [`02_Discovery_and_Evidentiary/PENDING_RESEARCH_AND_OPEN_ITEMS/`](../02_Discovery_and_Evidentiary/PENDING_RESEARCH_AND_OPEN_ITEMS/00_README_PENDING_AND_MISSING_EVIDENCE_HUB.md). Every `PENDING_PRIMARY_SOURCE` vector upgrades only with a locally hashed primary artifact (`PUBLIC_CAPTURE_UNAUTHENTICATED`) and later Phase H counsel sign-off (`VERIFIED`).",
        "",
        f"**Open `PENDING_PRIMARY_SOURCE` vectors:** **`{len(pending_rows)} / 240`** (**`{status_counts.get('PUBLIC_CAPTURE_UNAUTHENTICATED', 0)}`** `PUBLIC_CAPTURE_UNAUTHENTICATED` · **`0`** `VERIFIED`)",
        "",
        "| Vector ID | Year(s) | Node | Lead Source / Archive Target | Provisional Reference |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for r in pending_rows:
        yr = f"{r['year_start']}-{r['year_end']}" if r["year_end"] and r["year_end"] != r["year_start"] else str(r["year_start"])
        todo_md.append(
            f"| `{r['vector_id']}` | {yr} | {r['vector_name']} | {r['citation_lead']} — *{r['archive_target']}* | [`{r['provisional_exhibit'][:11]}`](../02_Discovery_and_Evidentiary/PENDING_RESEARCH_AND_OPEN_ITEMS/Provisional_Written_Reference_Exhibits/{r['provisional_exhibit']}) |"
        )
    todo_md.extend([
        "",
        "## Physical / Blocked / Large-File Non-Vector Items",
        "- **`PROV_EXH_01`:** Verbatim 1872 *Dominion Lands Act* (`35 Vict., c. 23`) scan (`canadiana.ca` HTTP 503; 1873/1876/1877/1890/1892 alternates hashed).",
        "- **`PROV_EXH_02`:** *R. v. Richard Secord* (1921) Edmonton preliminary-inquiry transcript (PAA); `LAC RG 13 Vol. 2170 file 1853`; `LAC RG 15 File 315770 Liber 151 Folio 165`.",
        "- **`PROV_EXH_03`:** Non-public HBCA, BMO, CPKC, Oblate & Diocesan internal ledgers.",
        "- **`PROV_EXH_04`:** *Alberta Sovereignty Act* (`S.A. 2022, c. A-33.8`) official King's Printer PDF (`HTTP 403`; overview in `MET-GAP-162`); TMX official `P.C. 2019-0820` OIC attachment (`attach=38162` was wrong OIC `2019-0834`, relocated); CanLII *Goodon* (`agent-tab-27`) CAPTCHA (**full 27-pp PDF already captured in `MET-GAP-157`**); CanLII *Hirsekorn* (`agent-tab-26`) inline PDF (**full 27-pp PDF already captured in `MET-GAP-099`**); **`MET-GAP-045` (`62.62 MB`) GitHub >50 MB warning for GRA**.",
        "",
    ])
    (TODO_ROOT / "README.md").write_text("\n".join(todo_md), encoding="utf-8", newline="\n")

    print(f"BUILT PENDING HUB: pending={len(pending_rows)}, errors_and_blocks={len(err_rows)}, prov_exhibits={len(PROV_EXHIBITS)} (mirrored x2 + TODO_PENDING_SOURCES/README.md)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
