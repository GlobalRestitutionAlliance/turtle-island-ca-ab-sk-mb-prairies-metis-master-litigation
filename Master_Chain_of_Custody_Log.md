# Master Chain of Custody Log: Métis Nation — Canada (Prairies)

> **Custodian:** Global Restitution Alliance Maintainer Council  
> **Remote:** `https://github.com/GlobalRestitutionAlliance/turtle-island-ca-prairies-metis-master-litigation`  
> **Hash Standard:** SHA-256 (NIST FIPS 180-4)  
> **Line Endings:** Strict Unix LF (`\n`)

## 1. Cryptographic Authentication Protocol

All vector records, matrices, pleadings, exhibits, tools, and `.meta.json` sidecars are SHA-256-indexed inside `VERIFICATION_KEYS/sha256_manifest.txt`. Raw captured web files in `03_Evidentiary_Exhibits/Immutable_Ledger/` retain exact received bytes.

## 2. Custody Ledger

| Timestamp (UTC) | Action | Target Instrument / Scope | Authorized Actor | Audit Status |
| :--- | :--- | :--- | :--- | :--- |
| **2026-12-28 06:10** | Initial Repo Architecture | Project Root & Universal Scaffolding (Phases A-C) | Maintainer Council | `SCAFFOLD_PENDING_REVIEW` |
| **2026-12-28 21:22** | Phase D Registry Scaffold | Initial 2-agent / 3-vector skeleton | Maintainer Council | `SCAFFOLD_PENDING_REVIEW` |
| **2026-12-30 05:37** | Pre-Bolster Backup | All 48 original files backed up to `99_Archives_and_Manifests/pre_bolster_backup/backup_20261230T053724Z/` | Automated Bolster Pipeline | `BACKUP_VERIFIED` |
| **2026-12-30 05:45** | Phase F Live Source Harvest | 36 seeded authoritative URLs; **12 captured** (`PUBLIC_CAPTURE_UNAUTHENTICATED`, incl. `parl.ca` Bills C-39, C-21, C-5, C-53), **24 failed** logged honestly | `harvest_public_sources.py` | `PUBLIC_CAPTURE_UNAUTHENTICATED` |
| **2026-12-30 05:52** | Vector Corpus & Matrix Build | 240 vectors (1608–2026), 615 bidirectional edges, 707 actors (699 T1 + 8 T2), 14 stratum crosswalks (CSV/MD/DOCX), correlation graph | `build_corpus_matrices.py` | `PENDING_PRIMARY_SOURCE / PUBLIC_CAPTURE_UNAUTHENTICATED` |
| **2026-12-30 06:00** | Litigation Drafts & DOCX Build | 18 formal-register counsel-gated drafts across `01`–`07` compiled to 18 DOCX bundles | `generate_docx_bundle.py` | `SCAFFOLD_PENDING_COUNSEL_REVIEW` |
| **2026-12-30 06:05** | `.antigravity/` Registry Expansion | 24 agents, 36 skills, 7 datasets, 4 rules, 6 templates, 5 workflows, 6 tools | `populate_antigravity_registries.py` | `ACTIVE_SCAFFOLD` |
| **2026-12-30 06:10** | Post-Expansion Audit & Manifest | `audit_corpus_integrity.py` (0 errors, 240 vectors, 615 edges, 0 CRLF) + `refresh_sha256_manifest.py` (332 SHA-256 entries, 0 drift) | Maintainer Council | `AUDIT_PASS_0_ERRORS` |
| **2026-12-30 06:18** | Phases F-2 / F-3 / F-4 Open-Archive Harvest | +55 artifacts (**67 total, 22.03 MB**): Bill C-39/C-5/C-21/C-53/C-15/C-38/C-69 full texts, 7 UK Imperial Acts, 12 IA OCR texts (Riel trial, Morris, Middleton, 1819 Red River Papers, Ross, Martin, Oliver, Jackson, US Scrip), 7 DCB bios, 3 OpenAlex indices, Manitoba Act 1870, Rupert's Land Order, Royal Proclamation 1763, American Declaration 1948 | `harvest_alternate_sources.py`, `harvest_historical_texts.py`, `harvest_gap_fill_texts.py` | `PUBLIC_CAPTURE_UNAUTHENTICATED` |
| **2026-12-30 06:26** | Final Charter & UN Treaty Capture + Magic-Byte Audit | +11 clean artifacts (**78 total, 22.67 MB**): Official UNDRIP `A/RES/61/295` PDF (`%PDF-1.4`), 1670 HBC Royal Charter (×3: Gutenberg/IA/Wikisource), ICCPR/ICERD/ICESCR (UMN), Royal Proclamation (Yale Avalon), Blake 1886 *Ministers on Trial*, IA search indices; 4 stray/stub probes relocated to `X:\scratch\` | Final Verification Pipeline | `PUBLIC_CAPTURE_UNAUTHENTICATED` |
| **2026-12-30 06:35** | Official SCC PDF Harvest (`MET-SCC-001`–`008`) | +8 `%PDF-`-verified official Supreme Court of Canada PDFs (**86 total, 26.47 MB**): *Powley*, *Blais*, *MMF*, *Daniels*, *Haida Nation*, *Mikisew Cree*, *Tsilhqot'in*, *Delgamuukw*; 2 wrong-ID PDFs (*Dubé*, *R. v. A.M.*) caught & relocated to `X:\scratch\`; *Cunningham* citation corrected to `[2011] 2 S.C.R. 670` | User-Verified Browser Session + Hash Pipeline | `PUBLIC_CAPTURE_UNAUTHENTICATED` |
| **2026-12-30 06:42** | Official SCC PDF Harvest Batch 2 (`MET-SCC-009`–`016`) | +8 `%PDF-`-verified official SCC PDFs (**94 total, 53.50 MB**): *Calder* (24.7 MB), *Shot Both Sides*, *Ref re Bill C-92*, *Ref re IAA*, *Cunningham*, *Lameman*, *Dumont*, *MB Language Order* `[1985] 2 S.C.R. 347`; all 11 `MET-SRC-013`–`023` SCC registry entries updated & captured | User-Verified Browser Session + Hash Pipeline | `PUBLIC_CAPTURE_UNAUTHENTICATED` |
| **2026-12-30 06:26** | Phase F-5 Genuine Gap Closure & SCC Completion (`MET-SCC-017`, `MET-TXT-016`, `MET-GAP-033`–`044`) | +14 clean official/primary artifacts (**108 total, 103.55 MB**): *Re Manitoba Language Rights* `[1985] 1 S.C.R. 721` (17/17 SCC complete!), *Statutes of Canada 1921* v. 1 OCR (verifying verbatim `S.C. 1921, c. 25, s. 20` — correcting secondary "s. 3" claims), executed Red River Métis Treaty PDF (129 pp) + RCAANC summary, *Île-à-la-Crosse* SKQB court suite (7 PDFs: approval reasons, 290-pp Order, Canada/SK agreements, 47-pp expert historical report, protocols), *MNC v. Chartier* `2026 ONSC 2586`, Senate APPA 41-1 Issue 25 & MNA/RCMR Scrip Booklet (2018); `MET-GAP-045` skipped (TLS error) | Built-in Browser (`item/60`) + Open Archive Harvest | `PUBLIC_CAPTURE_UNAUTHENTICATED` |

*(Zero `VERIFIED` or `AUTHENTICATED` legal status is asserted prior to human custodial authentication and Phase H counsel sign-off.)*
