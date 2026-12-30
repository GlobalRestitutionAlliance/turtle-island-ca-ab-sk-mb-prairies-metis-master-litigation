# PROV_EXH_01 — *Dominion Lands Act, 1872* (`35 Vict., c. 23`) Full Verbatim Scan Reference

**Status:** `REFERENCE_ONLY_PENDING_PRIMARY_ARTIFACT`  
**Generated (UTC):** `2026-12-30T11:34:05Z`  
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
