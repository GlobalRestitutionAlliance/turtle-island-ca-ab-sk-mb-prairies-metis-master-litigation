# Phase F-9 Final Open-Archive & Official-Gazette Sweep Log

**Executed:** 2026-12-30  
**Status:** ALL 9 new Phase F-9 captures = `PUBLIC_CAPTURE_UNAUTHENTICATED` (`0` `VERIFIED` pending custodial authentication and Phase H counsel sign-off).  
**Ledger Total After Phase F-9:** **`266` clean raw artifacts (`292.10 MB`)** + **`23` historical `*_FAILED.meta.json` receipts** (`0` missing sidecars, `0` SHA-256 mismatches, `0` orphans).

## 1. Verified Phase F-9 Captures (`+9` Net Clean Artifacts)

| Artifact ID | Filename | Bytes | SHA-256 (16) | Vector(s) Bound | Note |
| :--- | :--- | ---: | :--- | :--- | :--- |
| `MET-GAP-165` | `MET-GAP-165_Canada_Gazette_2019-06-22_TMX_PC_2019_820_OC65.html` | 20,509 | `de9225b96ef7bbe2` | `MET-VEC-0202` | *Canada Gazette*, Part I, Vol. 153, No. 25 (June 22, 2019) index. |
| `MET-GAP-166` | `MET-GAP-166_Alberta_OpenGov_a33p8_Record.html` | 53,210 | `82c341218f3d1b02` | `MET-VEC-0217` | Alberta Open Government record for `S.A. 2022, c. A-33.8` (`kings-printer.alberta.ca` PDF remains `403`). |
| `MET-GAP-167` | `MET-GAP-167_PBO_Overview_Contingent_Liabilities_Indigenous_Claims.html` | 388,232 | `288c63cb34168aaf` | `MET-VEC-0215` | PBO *Supplementary Estimates (A) 2024–25* (CIRNAC/ISC claims & reconciliation budget authorities; filename retained as originally written, note corrected). |
| `MET-GAP-168` | `MET-GAP-168_Northern_Flood_Agreement_1977_Hydro.html` | 58,360 | `1623ae5be14dcb8d` | `MET-VEC-0163` | Manitoba Hydro official corporate History portal (1977 NFA contract PDF remains open in `PROV_EXH_06`). |
| `MET-GAP-170` | `MET-GAP-170_CER_Trans_Mountain_and_Pipelines.html` | 22,599 | `bd1b0e49dcc29cae` | `MET-VEC-0191` | CER official project portal — *Enbridge Line 3 Replacement (`OH-002-2015`)*. |
| `MET-GAP-171` | `MET-GAP-171_CNSC_Uranium_Saskatchewan_Portal.html` | 42,138 | `eac1e244bf19705b` | `MET-VEC-0214` | CNSC official *Uranium mines and mills* portal (Athabasca Basin / SK). |
| `MET-GAP-172` | `MET-GAP-172_Canada_Gazette_2019-06-22_TMX_PC_2019_820_FullText.html` | 180,257 | `7e7a10c0655a4625` | `MET-VEC-0202` | **Official *Canada Gazette* Supplement (`sup1-eng.html`)** — full TMX `P.C. 2019-820` / `OC-65` & Amending Orders! |
| `MET-TXT-064` | `MET-TXT-064_31761116353228_IA_OCR.txt` | 208,687 | `3addc18a48f7a0be` | `MET-VEC-0154` | DBS *Census of the Prairie Provinces, 1946* (U of T IA OCR). |
| `MET-TXT-066` | `MET-TXT-066_crs-r43870.13_IA_OCR.txt` | 67,818 | `d80e582d9b59645c` | `MET-VEC-0191` | U.S. CRS `R43870` (June 7, 2019) — *Congressional Roll Call Votes on the Keystone XL Pipeline*. |

## 2. Noisy Keyword Relocations (File Retention Policy — Zero Deletions)
- `MET-TXT-061` (1893 *Brandon Mail*), `MET-TXT-062` (FCPP *Tides Foundation*), and `MET-TXT-063` (1915 *Blairmore Enterprise*) plus `.meta.json` sidecars were **moved** (never deleted) to `X:\scratch\metis_f9_noisy_ia_relocation_20261230_063322` with `README.md`, `restore.ps1`, and `X:\scratch\MANIFEST.jsonl` line.

## 3. Blocked / Persistent Failures (Logged in Pending Hub — Zero Bypass)
- `en.wikipedia.org` returned `HTTP 429` robot-policy rate limits (`MET-GAP-172`–`176` probes); `oas.org/en/iachr/reports/country.asp` returned `HTTP 403`; `aer.ca` news path returned `HTTP 404`; `cecmanitoba.ca` paths redirected to `404.html`; `archive.org` had no clean match for *Treaty of Ryswick (1697)* (`MET-TXT-060`) or *Brady/Norris* (`MET-TXT-065`).
- All **`16`** remaining `PENDING_PRIMARY_SOURCE` vectors (`MET-VEC-0013`, `0126`–`0128`, `0147`, `0151`, `0164`, `0175`, `0193`–`0196`, `0209`–`0211`, `0213`) plus `PROV_EXH_01`–`04` physical/403/503 items are documented in `TODO_PENDING_SOURCES/README.md` and `02_Discovery_and_Evidentiary/PENDING_RESEARCH_AND_OPEN_ITEMS/`.

## 4. Pipeline Totals After Phase F-9
- **`vector_artifact_bindings.yaml`:** `201` rules (`266 / 266` artifacts bound, `0` orphans).
- **Vector statuses:** **`224`** `PUBLIC_CAPTURE_UNAUTHENTICATED` (**`93.3%`**) · **`16`** `PENDING_PRIMARY_SOURCE` · **`0`** `VERIFIED` · **`0`** single-family warnings.
