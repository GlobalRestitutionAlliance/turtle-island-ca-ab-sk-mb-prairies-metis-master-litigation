# Phase F-8 Alternate-Source Closure & Pending-Evidence Hub Log

**Executed:** 2026-12-30  
**Status:** ALL 16 new Phase F-8 captures = `PUBLIC_CAPTURE_UNAUTHENTICATED` (`0` `VERIFIED` pending human custodial authentication and Phase H counsel sign-off).  
**Ledger Total After Phase F-8:** **`257` clean raw artifacts (`291.11 MB`)** + **`23` historical `*_FAILED.meta.json` audit receipts** (`0` missing sidecars, `0` SHA-256 mismatches, `0` orphans).

## 1. Phase F-8 Captures (`+16` Net Clean Artifacts)

| Artifact ID | Filename | Bytes | SHA-256 (16) | Vector(s) Bound | Key Note |
| :--- | :--- | ---: | :--- | :--- | :--- |
| `MET-GAP-157` | `MET-GAP-157_R_v_Goodon_2008_MBPC_59_CAID.pdf` | 77,735 | `8f12fd73db90dd34` | `MET-VEC-0181` | Full 27-pp judgment PDF via `caid.ca` (zero CanLII CAPTCHA bypass). **Corrected judgment delivery date** in `MET-VEC-0181` from `2008-05-05` → **`2009-01-08`** (`J. Combs, P.J.`, Brandon, MB, neutral citation `2008 MBPC 59`). |
| `MET-GAP-158` | `MET-GAP-158_Treaty_No_5_1875_1910_RCAANC.html` | 79,485 | `ff6a589e66025146` | `MET-VEC-0119` | Official RCAANC *Treaty No. 5* (1875 & 1908–1910 Adhesions). |
| `MET-GAP-159` | `MET-GAP-159_Treaty_No_11_1921_RCAANC.html` | 47,431 | `a1f6a4dbd1fed721` | `MET-VEC-0130` | Official RCAANC *Treaty No. 11* (1921) & Adhesion (1922) with Reports. |
| `MET-GAP-160` | `MET-GAP-160_Bill_C45_Jobs_and_Growth_Act_2012_SC_2012_c31.html` | 48,976 | `3aa92eb40c55fafb` | `MET-VEC-0189` | Official `parl.ca` Bill C-45 (`41-1`) Royal Assent page. |
| `MET-GAP-161` | `MET-GAP-161_Saskatchewan_First_Act_SS_2023_c9_FAOLEX.pdf` | 193,185 | `fa53bff72963c199` | `MET-VEC-0217` | 10-pp PDF of *The Saskatchewan First Act*, `S.S. 2023, c. 9`. |
| `MET-GAP-162` | `MET-GAP-162_Alberta_Sovereignty_Act_SA_2022_cA33p8.html` | 48,844 | `9038bcacbbba081d` | `MET-VEC-0217` | Official `alberta.ca` overview (`kings-printer.alberta.ca` PDF returned `403`, tracked in `PROV_EXH_04`). |
| `MET-GAP-163` | `MET-GAP-163_TMX_Approval_PC_2019_0820.html` | 424,404 | `49001d3731df9501` | `MET-VEC-0202` | TMX secondary mirror referencing `P.C. 2019-0820` (official OIC PDF tracked in `PROV_EXH_04`; initial wrong-ID `attach=38162` `P.C. 2019-0834` relocated to `X:\scratch\metis_f8_wrong_oic_relocation_20261230_062249`). |
| `MET-GAP-164` | `MET-GAP-164_Bill_C45_Jobs_and_Growth_Act_2012_41-1_C-45_3.pdf` | 1,752,841 | `9f9344d0c41adef4` | `MET-VEC-0189` | Full 430-pp official Parliament of Canada PDF of Bill C-45 (`C-45_3.PDF`). |
| `MET-TXT-051` | `MET-TXT-051_P000079_IA_OCR.txt` | 64,221 | `5bcbda0fe8b9b36a` | `MET-VEC-0025` | J.B. Tyrrell, *Journeys of David Thompson* (IA OCR). |
| `MET-TXT-052` | `MET-TXT-052_voyagesfrommont00mackgoog_IA_OCR.txt` | 505,050 | `8ab6696137fbecdc` | `MET-VEC-0027` | Alexander Mackenzie, *Voyages from Montreal* (IA OCR). |
| `MET-TXT-053` | `MET-TXT-053_cihm_991010_IA_OCR.txt` | 10,248 | `708099ebde6746cf` | `MET-VEC-0120` | G.F. Shepley, K.C., *Report re Grand Trunk Pacific Securities* (IA OCR). |
| `MET-TXT-054` | `MET-TXT-054_19071908v42i18p59_0527_IA_OCR.txt` | 162,641 | `67898b04f4d390bd` | `MET-VEC-0121` | *Report of the Royal Commission on the Grain Trade of Canada 1906* (1908 Sessional Paper No. 59A, IA OCR). |
| `MET-TXT-055` | `MET-TXT-055_31761117117317_IA_OCR.txt` | 1,161,337 | `648a33b10c15a754` | `MET-VEC-0139` | *Rowell-Sirois Royal Commission Briefs & Submissions* (IA OCR). |
| `MET-TXT-057` | `MET-TXT-057_P000710_IA_OCR.txt` | 540,381 | `f9e84d01d1cfc398` | `MET-VEC-0057` | *Trial of Ambroise D. Lepine* (1874, Peel IA OCR). |
| `MET-TXT-058` | `MET-TXT-058_P000815_IA_OCR.txt` | 49,614 | `56d00b4a137f433a` | `MET-VEC-0051`, `0062` | Confidential Dept. of the Interior / Donald A. Smith correspondence on HBC lands (June 29, 1877, Peel IA OCR). |
| `MET-TXT-059` | `MET-TXT-059_P001777_IA_OCR.txt` | 384,853 | `fee191780a604001` | `MET-VEC-0048`, `0062` | *Short History of Surveys — Dominion Lands System, 1869–1889* (1892 Sessional Papers No. 13, Peel IA OCR). |

## 2. Wrong-ID Relocation Receipt (File Retention Policy — Zero Deletions)
- Initial `MET-GAP-163` (`orders-in-council.canada.ca/attachment.php?attach=38162`) returned `P.C. 2019-0834` instead of TMX `P.C. 2019-0820`. Moved (never deleted) with `.meta.json` to `X:\scratch\metis_f8_wrong_oic_relocation_20261230_062249` with `README.md`, `restore.ps1`, and `X:\scratch\MANIFEST.jsonl` line.

## 3. Pending-Evidence Hub & Sister-Repo Alignment
- Built **`02_Discovery_and_Evidentiary/PENDING_RESEARCH_AND_OPEN_ITEMS/`** (Cuba baseline: `00_README_PENDING_AND_MISSING_EVIDENCE_HUB.md`, `PENDING_VECTORS_RESEARCH_WORKLIST.csv`, `OPEN_PORTAL_ERRORS_AND_BLOCKED_CAPTURES.csv`, and `Provisional_Written_Reference_Exhibits/PROV_EXH_01..06`).
- Mirrored `Provisional_Written_Reference_Exhibits/` inside **`03_Evidentiary_Exhibits/Provisional_Written_Reference_Exhibits/`**.
- Built root **`TODO_PENDING_SOURCES/README.md`** matching all `US_TURTLE_ISLAND_NATIVES` sister repos.

## 4. Pipeline Rebuild Summary
- **`vector_artifact_bindings.yaml`:** `196` vector rules (`257 / 257` artifacts bound, `0` orphans).
- **Vector statuses:** **`219`** `PUBLIC_CAPTURE_UNAUTHENTICATED` (`91.3%`) · **`21`** `PENDING_PRIMARY_SOURCE` · **`0`** `VERIFIED` · **`0`** single-family warnings.
- **Drafts & DOCX:** `18 / 18` drafts re-wired with live SHA-256 pin-cites; `18 / 18` `.docx` bundles rebuilt.
- **Strata Miner v3:** `113` core primary documents scanned across `42` actors/mechanisms; `789` raw extracted quantities/refs; `23` House `CC39` briefs.
