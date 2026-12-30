#!/usr/bin/env python3
"""
Marker-Safe Litigation Draft Pin-Cite Injector — Prairie Metis Master Litigation
Appends/updates a structured, formal-register Schedule of Locally Hashed Primary Exhibits
& Clause/Page Pin-Cites (bounded by <!-- AUTO-PRIMARY-PINCITES:START/END -->) across all
18 substantive litigation drafts in 01_Pleadings_and_Complaints .. 09_Enforcement_and_Restitution,
preserving 100% of authored prose outside the markers and pulling live SHA-256 digests
straight from 03_Evidentiary_Exhibits/Immutable_Ledger/*.meta.json.

Doctrine: Zero fabrication; zero VERIFIED claims (all captures PUBLIC_CAPTURE_UNAUTHENTICATED);
restitution pool strictly UNQUANTIFIED. Strict Unix LF.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
LEDGER = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
M_START = "<!-- AUTO-PRIMARY-PINCITES:START -->"
M_END = "<!-- AUTO-PRIMARY-PINCITES:END -->"

LIT_DIRS = [
    "01_Pleadings_and_Complaints",
    "02_Discovery_and_Evidentiary",
    "04_Motions_and_Briefs",
    "05_International_Tribunals",
    "07_Strategic_Doctrines_and_Red_Team",
    "08_Trial_and_Appellate_Prep",
    "09_Enforcement_and_Restitution",
]


def load_live_ledger() -> dict[str, dict]:
    idx: dict[str, dict] = {}
    for mp in sorted(LEDGER.glob("*.meta.json")):
        if mp.name.endswith("_FAILED.meta.json"):
            continue
        m = json.loads(mp.read_text(encoding="utf-8"))
        aid = (m.get("source_id") or m.get("artifact_id") or "").replace("_", "-").strip()
        fn = (m.get("artifact_filename") or m.get("filename") or "").strip()
        fp = LEDGER / fn
        if aid and fn and fp.is_file():
            raw = fp.read_bytes()
            idx[aid] = {"aid": aid, "fn": fn, "bytes": len(raw), "sha": hashlib.sha256(raw).hexdigest()}
    return idx


# Per-draft curated exhibit + clause/page pin-cite specifications (artifact ID -> pin-cite note)
DRAFT_SPECS: dict[str, list[tuple[str, str]]] = {
    "Statement_of_Claim_Bill_C39_Constitutional_and_UNDRIP_Challenge.md": [
        ("MET-ALT-002", "Bill C-39 Royal Assent (`S.C. 2026, c. 36`): `Métis=0`, `UNDRIP=0`, `FPIC=0`, `accommodat*=0`, `Indigenous=64`, `s.35=34`, `consult*=79`, `exempt*=36`, `National Interest=53`, `one year=9`; Part 1 Div. 1 & 3 (*Crown consultation hub*), Div. 2 (*region of national interest*), cl. 114 (*Federal Courts Act*), cl. 291 (*ATIA*), *Northern Pipeline Act* s. 7(1), Div. 4 (*CNWA* ministerial shift)."),
        ("MET-ALT-003", "Bill C-5 Royal Assent (`S.C. 2025, c. 2`, *Building Canada Act* — 20-day enactment baseline)."),
        ("MET-GAP-071", "House `CC39` Brief — Otipemisiwak Métis Government (9 pp; `Métis=60`, `s.35=12`, `FPIC=5`, `UNDRIP=3`)."),
        ("MET-GAP-072", "House `CC39` Brief — Métis National Council (10 pp; `Métis=44`, `s.35=6`)."),
        ("MET-GAP-130", "Senate `CSCF` Brief — Otipemisiwak Métis Government (`Brief_OMG_e.pdf`, 773 KB)."),
        ("MET-GAP-087", "House `CC39` Proponent Counter-Brief — Enbridge Inc. (6 pp; `consult*=31`, `Métis=0`, `s.35=0`, `UNDRIP=0`, `FPIC=0`)."),
        ("MET-SCC-003", "*Manitoba Metis Federation Inc. v. Canada (AG)*, 2013 SCC 14 (declaratory relief & honour of the Crown)."),
        ("MET-SCC-006", "*Mikisew Cree First Nation v. Canada*, 2018 SCC 40 (law-making bar pleaded around via executive OIC/permit targets)."),
        ("MET-SCC-010", "*Shot Both Sides v. Canada*, 2024 SCC 12 (declaratory relief survives statutory limitation bars)."),
    ],
    "Draft_Application_Judicial_Review_and_Constitutional_Question_Bill_C39.md": [
        ("MET-ALT-002", "`S.C. 2026, c. 36` enacted text: cl. 114 (*Federal Courts Act* amendment), Part 1 Divs. 1–7 executive/OIC powers, *Northern Pipeline Act* s. 7(1)."),
        ("MET-SCC-005", "*Haida Nation v. British Columbia (Minister of Forests)*, 2004 SCC 73 (post-enactment executive duty to consult & accommodate)."),
        ("MET-SCC-012", "*Reference re Impact Assessment Act*, 2023 SCC 23 (federal jurisdiction boundaries)."),
        ("MET-ALT-006", "*UNDRIP Act*, `S.C. 2021, c. 14` (Bill C-15 Royal Assent text, ss. 4–6 alignment mandate)."),
        ("MET-GAP-121", "Senate `CSCF` Brief — Indigenous Bar Association in Canada (`Brief_IBA_e.pdf`)."),
    ],
    "Statement_of_Claim_Historic_Scrip_Dispossession_Class_Action.md": [
        ("MET-GAP-060", "*Acts of the Parliament of Canada, 1921* (11–12 Geo. V, Vol. 1, 420-pp scan): visually verified **p. 121 `[Assented to 4th June, 1921.]`** & **p. 128 (`c. 25, s. 20`)** adding `s. 1140(1)(a)(iv)` 3-year half-breed scrip prosecution bar."),
        ("MET-GAP-050", "Senate APPA 41-1 Issue 25 Official PDF (44 pp; `Secord=17`, `Flora Taylor=4`, `s.1140=12`, Bill 138, Jul 21, 1921 drop, Apr 24, 1922 Bill 54)."),
        ("MET-GAP-051", "Frank J. Tough (2013), *'Full Circle'* (*JAED* Vol. 8 No. 2, DOI `10.29173/jaed331` — scrip individualization & property-rights forensics)."),
        ("MET-GAP-044", "MNA / RCMR *Scrip Booklet* (2018, 28 pp): pin-cites `LAC RG13 Vol. 2170 file 1853` (Oct 14, 1921 DOJ opinion) & `LAC RG15 File 315770 Liber 151 Folio 165` (37 Lac La Biche assignments = `8,880 acres`)."),
        ("MET-GAP-045", "Zachary Davis UAlberta RCMR Scrip Presentation PDF (62 pp, 62.6 MB; March 1921 John Graham complaint against Richard Secord)."),
        ("MET-TXT-031", "1886 *Detailed Report upon All Claims to Land — North-West Half-Breed Grant* (original Commission report OCR)."),
        ("MET-TXT-032", "1888 *North-West Half-Breed Claims Commission* (Goulet-Coté Commission OCR)."),
        ("MET-SCC-003", "*MMF v. Canada*, 2013 SCC 14 (ss. 31–32 dishonourable delay & non-barred declarations)."),
        ("MET-SCC-014", "*Canada (AG) v. Lameman*, 2008 SCC 14 (adverse limitations precedent confronted directly)."),
    ],
    "Statement_of_Claim_Excluded_Metis_Schools_and_Sixties_Scoop.md": [
        ("MET-GAP-033", "*Gardiner et al. v. AG Canada & Saskatchewan* (`KBG 936 of 2025`), SKQB Settlement Approval Reasons (Justice R.C. Wempe, Apr 29, 2026, 38 pp)."),
        ("MET-GAP-040", "SKQB Formal Certification and Settlement Approval Order (`KBG 936 of 2025`, 290 pp)."),
        ("MET-GAP-034", "Executed *Île-à-la-Crosse* Settlement Agreement with Canada (2026, 134 pp) & Saskatchewan (`MET-GAP-035`, 51 pp)."),
        ("MET-GAP-041", "Court-filed Expert Historical Report on the *Île-à-la-Crosse* Boarding School (`KBG 936 of 2025`, 47 pp)."),
        ("MET-GAP-068", "TRC Final Report Vol. 3: *Canada's Residential Schools: The Métis Experience* (2015, 97-pp full PDF)."),
        ("MET-GAP-065", "RCAP Final Report Vol. 4 (*Perspectives and Realities*, Ch. 5 Métis Perspectives, IA OCR)."),
        ("MET-SCC-011", "*Reference re An Act respecting First Nations, Inuit and Métis children, youth and families* (Bill C-92), 2024 SCC 5."),
    ],
    "ATIA_and_Provincial_FOIP_Request_Schedules.md": [
        ("MET-ALT-002", "`S.C. 2026, c. 36` cl. 291 (*Access to Information Act* amendment) & Part 1 *Crown consultation hub* / Major Projects Office records."),
        ("MET-GAP-070", "House `CC39` `GetBriefs` Index (306 briefs; confirms `0` MMF/MN-S briefs on House record) + `MET-GAP-156` (Senate `CSCF` 158-org DOM index)."),
        ("MET-GAP-044", "Pin-cited federal archival call numbers: `LAC RG13 Vol. 2170 file 1853` (Oct 14, 1921 DOJ scrip memo) & `LAC RG15 File 315770 Liber 151 Folio 165`."),
        ("MET-GAP-055", "Gabriel Dumont Institute *Métis Genealogical Research* (2020, 10 pp — `RG 15` / Canadiana `C-149xx` microfilm series)."),
    ],
    "Master_Archival_Production_and_Subpoena_Schedule.md": [
        ("MET-TXT-013", "1670 Hudson's Bay Company Royal Charter (`MET-TXT-014` 1865 print; `MET-GAP-027` Wikisource) & `MET-GAP-057` (1869 *Deed of Surrender* Schedule C)."),
        ("MET-TXT-019", "1863 *International Financial Society Ltd.: Issue of Stock in the HBC* + `MET-TXT-020` (1857 UK HBC Select Committee, 2.82 MB) + `MET-TXT-058` (1877 Confidential Dept. of Interior / Donald A. Smith HBC lands correspondence)."),
        ("MET-GAP-158", "*Treaty No. 5* (1875 & 1908–1910 Adhesions, RCAANC full text) + `MET-GAP-159` (*Treaty No. 11*, 1921, RCAANC full text) — Numbered Treaty/scrip overlap production anchors."),
        ("MET-TXT-017", "1881 *CPR Contract and Act* (`44 Vict., c. 1`) + `MET-TXT-018` (1882 *CPR Royal Commission Vol. I Evidence*, 3.56 MB) + `MET-TXT-037` (1873 *Pacific Scandal RC*)."),
        ("MET-TXT-025", "*The Centenary of the Bank of Montreal, 1817–1917* (`Smith=28`, `Stephen=12`, `Angus=6`) + `MET-TXT-026` (*Lord Strathcona*, 1914)."),
        ("MET-TXT-022", "Oblate primary records: *La mission de Saint-Albert, O.M.I.* (Lacombe, 1919) & `MET-TXT-023` (Mgr Taché *Rapport*, 1887)."),
        ("MET-GAP-056", "LAC `RG 15` series mirror (`lac-bac.gc.ca`) + `MET-GAP-093` (`collectionscanada.ca`) + `MET-TXT-031`/`032` (1886/1888 Scrip Commissions)."),
    ],
    "Expert_Mandates_and_Canada_Evidence_Act_Protocol.md": [
        ("MET-SCC-008", "*Delgamuukw v. British Columbia*, [1997] 3 S.C.R. 1010 (admissibility & weight of Indigenous oral history)."),
        ("MET-SCC-001", "*R. v. Powley*, 2003 SCC 43 (ethnohistorical & community-continuity evidentiary framework)."),
        ("MET-GAP-041", "Exemplar filed expert report: *Île-à-la-Crosse* School History (`KBG 936 of 2025`, 47 pp)."),
        ("MET-GAP-051", "Exemplar forensic scrip scholarship: Frank J. Tough (2013), *JAED* Vol. 8 No. 2 (`10.29173/jaed331`) + `MET-GAP-100` (CIRL Paper #81)."),
        ("MET-TXT-034", "Early ethnohistorical primary baseline: La Vérendrye Journals (`1731–1743`), `MET-TXT-035` (Hind `1857–1860`), `MET-TXT-039` (Hornaday `1889` bison)."),
    ],
    "Legal_Memo_Bill_C39_Constitutional_and_UNDRIP_Analysis.md": [
        ("MET-ALT-002", "`S.C. 2026, c. 36` Royal Assent full text (1.63 MB): exact clause audit (`Métis=0`, `UNDRIP=0`, `FPIC=0`, `accommodat*=0`, cl. 114 *FCA*, cl. 291 *ATIA*, *Crown consultation hub*)."),
        ("MET-GAP-071", "House `CC39` Métis/FN vs. Industry Asymmetry: 3 Métis briefs (`Métis=138`, `s.35=25`) & 14 FN/Indigenous briefs (`UNDRIP=51`, `FPIC=89`) vs. 4 Industry briefs (`Métis=0`, `UNDRIP=0`, `FPIC=0`)."),
        ("MET-GAP-125", "Senate `CSCF` Métis Briefs: MNC (`MET-GAP-125`), MNO (`MET-GAP-126`), Otipemisiwak (`MET-GAP-130`), plus 39 FN/Indigenous briefs (`MET-GAP-112`–`155`)."),
        ("MET-ALT-006", "*UNDRIP Act*, `S.C. 2021, c. 14`, s. 5 + `MET-GAP-028` (official UNDRIP `A/RES/61/295` PDF)."),
        ("MET-SCC-006", "*Mikisew Cree*, 2018 SCC 40; `MET-SCC-005` *Haida Nation*, 2004 SCC 73; `MET-SCC-010` *Shot Both Sides*, 2024 SCC 12."),
    ],
    "Legal_Memo_Limitations_1921_Criminal_Code_and_Declaratory_Relief.md": [
        ("MET-GAP-060", "*Acts of the Parliament of Canada, 1921* (420-pp scan): **p. 121 `[Assented to 4th June, 1921.]`**; **p. 128 (`c. 25, s. 20`)** enacting `s. 1140(1)(a)(iv)` (correcting secondary web summaries that mis-cited 's. 3')."),
        ("MET-GAP-050", "Senate APPA 41-1 Issue 25 Official PDF (44 pp): Apr 5, 1921 Flora Taylor testimony (`s. 467`, `$5,000` bail), Bill 138 insertion, Jul 21, 1921 withdrawal, Apr 24, 1922 Bill 54."),
        ("MET-SCC-014", "*Canada (AG) v. Lameman*, 2008 SCC 14 + `MET-GAP-102` (Osgoode *TheCourt.ca* summary-judgment/limitations analysis)."),
        ("MET-SCC-003", "*MMF v. Canada*, 2013 SCC 14 + `MET-SCC-015` (*Dumont v. Canada*, [1990] 1 S.C.R. 279)."),
        ("MET-SCC-010", "*Shot Both Sides v. Canada*, 2024 SCC 12 + `MET-GAP-103` (JFK Law declaratory-relief analysis)."),
    ],
    "Legal_Memo_Statutory_Interaction_C21_C39_C53_C5.md": [
        ("MET-ALT-002", "Bill C-39 (`S.C. 2026, c. 36`, 86 days to Royal Assent) vs. `MET-ALT-003` Bill C-5 (`S.C. 2025, c. 2`, 20 days to Royal Assent)."),
        ("MET-ALT-004", "Bill C-21 (45-1 First Reading text) + `MET-SRC-002` (`parl.ca` 300+ days stalled) + `MET-ALT-042` (OpenParliament debate tracker)."),
        ("MET-GAP-037", "Executed *Red River Métis Self-Government Recognition and Implementation Treaty* (Nov 30, 2024, 129-pp PDF) + `MET-GAP-039` (RCAANC summary — confirms land/harvesting scope carve-outs)."),
        ("MET-ALT-005", "Bill C-53 (44-1 First Reading text — died on order paper) + `MET-SRC-004`."),
        ("MET-GAP-164", "Bill C-45 (`41-1`, *Jobs and Growth Act, 2012*, `S.C. 2012, c. 31`, 430-pp official PDF) + `MET-GAP-161` (*Saskatchewan First Act*, `S.S. 2023, c. 9`, 10-pp PDF) + `MET-GAP-162` (*Alberta Sovereignty Act* overview) — statutory genealogy leading to Bill C-39."),
        ("MET-GAP-038", "*Métis National Council Secretariat Inc. v. Chartier*, `2026 ONSC 2586` (Merritt J., May 4, 2026, 15 pp — intra-Métis governance split context)."),
    ],
    "Notice_of_Motion_Interlocutory_Injunction_and_Certification.md": [
        ("MET-ALT-002", "`S.C. 2026, c. 36` executive implementation triggers (Part 1 Div. 2 regional designations, Div. 4 *CNWA* exemptions, 1-year assessment cap)."),
        ("MET-SCC-005", "*Haida Nation v. BC*, 2004 SCC 73 (irreparable harm from unconsulted physical/regulatory alteration of Indigenous territories)."),
        ("MET-GAP-040", "Class-certification benchmark: *Gardiner et al.* (`KBG 936 of 2025`) SKQB Certification & Settlement Approval Order (290 pp) + `MET-GAP-033` Approval Reasons (38 pp)."),
        ("MET-GAP-138", "Prairie overlap/coalition context: Senate `CSCF` briefs by FSIN (`MET-GAP-138`), File Hills Qu'Appelle (`MET-GAP-139`), Cold Lake FN (`MET-GAP-118`), AMC (`MET-GAP-112`), OMG (`MET-GAP-130`)."),
    ],
    "IACHR_Petition_Framework_Prairie_Metis.md": [
        ("MET-GAP-002", "*American Declaration of the Rights and Duties of Man* (1948) — governing OAS instrument (Canada has NOT ratified the American Convention or accepted IACtHR jurisdiction)."),
        ("MET-GAP-028", "Official UNDRIP `A/RES/61/295` PDF (interpretive corpus juris alongside Arts. II, XVIII, XXI, XXIII of the American Declaration)."),
        ("MET-TXT-045", "MMIWG National Inquiry Final Report (2019, IA OCR) + `MET-GAP-068` (TRC Vol. 3 *The Métis Experience*, 97-pp PDF)."),
        ("MET-ALT-002", "`S.C. 2026, c. 36` (domestic exhaustion analysis re *Mikisew Cree* `MET-SCC-006` legislative consultation bar)."),
    ],
    "UN_Treaty_Bodies_SRIP_and_OECD_NCP_Templates.md": [
        ("MET-GAP-028", "UNDRIP (`A/RES/61/295`, official UN Digital Library PDF, 57 KB)."),
        ("MET-GAP-018", "`ICCPR` (Arts. 1, 2, 26, 27 — UMN Human Rights Library) + `MET-GAP-019` (`ICERD` Early Warning / Urgent Action) + `MET-GAP-020` (`ICESCR`)."),
        ("MET-GAP-067", "RCAP Final Report Vols. 1–5 (`MET-GAP-063`–`067`, complete U of T digitization OCR)."),
        ("MET-GAP-087", "Corporate proponent submissions on Bill C-39 for OECD NCP due-diligence comparison: Enbridge (`MET-GAP-087`), RAC (`MET-GAP-088`), MAC (`MET-GAP-089`), BCA (`MET-GAP-090`)."),
    ],
    "Adversarial_Red_Team_Memo_Crown_and_Corporate_Defenses.md": [
        ("MET-SCC-006", "Defense 1 — *Mikisew Cree*, 2018 SCC 40 (no duty to consult on law-making; countered via post-assent executive OICs/permits + s. 5 UNDRIP Act declarations)."),
        ("MET-SCC-014", "Defense 2 — *Lameman*, 2008 SCC 14 + `MET-GAP-102` (limitations bar on historic damages; countered via *MMF* `MET-SCC-003` & *Shot Both Sides* `MET-SCC-010`)."),
        ("MET-SCC-002", "Defense 3 — *R. v. Blais*, 2003 SCC 44 (Métis excluded from 1930 NRTA `MET-ALT-012` 'Indians' hunting para. 13)."),
        ("MET-GAP-099", "Defense 4 — *R. v. Hirsekorn*, `2013 ABCA 242` (Judgment July 4, 2013; Docket `1101-0297-A`; `[2013] 8 W.W.R. 677`, `556 A.R. 53`, 289 KB PDF) + `MET-GAP-100` (CIRL Paper #81 — strict site-specific pre-1874 Plains proof hurdle); contrasted with *R. v. Goodon*, `2008 MBPC 59` (`MET-GAP-157`, delivered Jan 8, 2009, 27-pp PDF)."),
        ("MET-SCC-013", "Defense 5 — *Alberta v. Cunningham*, 2011 SCC 37, `[2011] 2 S.C.R. 670` (*Indian Act* status-exclusion saved under Charter s. 15(2))."),
        ("MET-GAP-038", "Defense 6 — Intra-Métis representation & First Nations overlap disputes (*MNC v. Chartier*, `2026 ONSC 2586`; `MET-GAP-073` MNO vs. `MET-GAP-037` MMF Treaty vs. `MET-GAP-074`/`117` AFN/COO)."),
    ],
    "Multi_Forum_Litigation_Sequencing_Playbook.md": [
        ("MET-ALT-002", "Track 1 Trigger: `S.C. 2026, c. 36` OICs / *Crown consultation hub* actions (`cl. 114` *Federal Courts Act* JR window)."),
        ("MET-SCC-010", "Track 2 Anchor: *Shot Both Sides*, 2024 SCC 12 + *MMF*, 2013 SCC 14 (`MET-SCC-003`) superior-court declaratory actions."),
        ("MET-GAP-033", "Track 3 Benchmark: *Île-à-la-Crosse* (`KBG 936 of 2025`) SKQB class settlement architecture (`MET-GAP-033`–`036`, `040`–`042`)."),
        ("MET-GAP-028", "Track 4 Parallel International Filing: UNDRIP `A/RES/61/295`, `ICERD` (`MET-GAP-019`), `ICCPR` (`MET-GAP-018`), IACHR (`MET-GAP-002`)."),
    ],
    "Evidentiary_Preservation_and_Counsel_Risk_Audit.md": [
        ("MET-GAP-060", "Visual scan verification rule exemplified: `S.C. 1921, c. 25` OCR read `'Jdh June, 1921'`, resolved via 420-pp scan p. 121 (`[Assented to 4th June, 1921.]`)."),
        ("MET-SCC-013", "Citation hygiene exemplified: *Alberta v. Cunningham*, 2011 SCC 37 verified as `[2011] 2 S.C.R. 670` (Docket `33340`)."),
        ("MET-GAP-038", "Representation/standing conflict check: *MNC Secretariat Inc. v. Chartier*, `2026 ONSC 2586` (Merritt J., May 4, 2026)."),
    ],
    "Trial_Appellate_Intervener_and_Oral_History_Protocol.md": [
        ("MET-SCC-008", "*Delgamuukw v. BC*, [1997] 3 S.C.R. 1010 + `MET-SCC-007` (*Tsilhqot'in Nation v. BC*, 2014 SCC 44)."),
        ("MET-SCC-001", "*R. v. Powley*, 2003 SCC 43 + `MET-SCC-004` (*Daniels v. Canada*, 2016 SCC 12) + `MET-SCC-009` (*Calder*, [1973] S.C.R. 313)."),
        ("MET-SCC-017", "*Re Manitoba Language Rights*, `[1985] 1 S.C.R. 721` (June 13, 1985 main opinion) + `MET-SCC-016` (`[1985] 2 S.C.R. 347` Order) + `MET-GAP-011` (*Manitoba Act, 1870*)."),
        ("MET-TXT-001", "*The Queen vs. Louis Riel* (1886 trial transcript OCR) + `MET-TXT-015` (Edward Blake 1886) + `MET-TXT-040` (1886 Rebellion Trials Epitome)."),
    ],
    "Restitution_Methodology_Trust_Governance_and_Bill_C39_Amendments.md": [
        ("MET-ALT-002", "`S.C. 2026, c. 36` statutory amendment targets (non-derogation, s. 35/UNDRIP Act s. 5 FPIC floor, removal of 1-year cap where consultation unfulfilled)."),
        ("MET-GAP-071", "Draft Métis amendment language benchmarks: Otipemisiwak (`MET-GAP-071` / `MET-GAP-130`), MNC (`MET-GAP-072` / `MET-GAP-125`), MNO (`MET-GAP-073` / `MET-GAP-126`)."),
        ("MET-GAP-034", "Modern compensation/trust comparator: *Île-à-la-Crosse* Canada/SK Settlement Agreements (`MET-GAP-034`, `035`) & Protocols (`MET-GAP-036`, `042`)."),
        ("MET-GAP-051", "Forensic scrip-valuation methodology inputs: Tough (2013) *JAED* (`MET-GAP-051`), MNA/RCMR Booklet (`MET-GAP-044`), 1886/1888 Commission Reports (`MET-TXT-031`, `032`) — **aggregate damages remain strictly `UNQUANTIFIED`**."),
    ],
}


def render_schedule(ledger: dict[str, dict], rows: list[tuple[str, str]]) -> str:
    lines = [
        M_START,
        "",
        "---",
        "",
        "## SCHEDULE OF LOCALLY HASHED PRIMARY EXHIBITS & PIN-CITES (`PUBLIC_CAPTURE_UNAUTHENTICATED`)",
        "",
        "> *Auto-wired from `03_Evidentiary_Exhibits/Immutable_Ledger/*.meta.json` (`wire_primary_pincites_to_drafts.py`). All SHA-256 digests verified against local raw bytes; zero `VERIFIED` status asserted prior to human custodial authentication and Phase H counsel sign-off.*",
        "",
        "| Exhibit ID | Local Filename | Bytes | SHA-256 (first 16) | Verified Clause / Page / Pin-Cite Note |",
        "| :--- | :--- | ---: | :--- | :--- |",
    ]
    for aid, note in rows:
        if aid not in ledger:
            raise KeyError(f"Exhibit {aid} missing from Immutable_Ledger!")
        rec = ledger[aid]
        clean_note = note.replace("|", "/")
        lines.append(
            f"| `{aid}` | `{rec['fn']}` | {rec['bytes']:,} | `{rec['sha'][:16]}…` | {clean_note} |"
        )
    lines.append("")
    lines.append(M_END)
    return "\n".join(lines)


def main() -> int:
    ledger = load_live_ledger()
    updated_count = 0
    for dname in LIT_DIRS:
        d = REPO_ROOT / dname
        for md in sorted(d.glob("*.md")):
            if md.name.endswith("_Scaffold.md"):
                continue
            if md.name not in DRAFT_SPECS:
                raise KeyError(f"Unmapped substantive draft: {md.name}")
            block = render_schedule(ledger, DRAFT_SPECS[md.name])
            cur = md.read_text(encoding="utf-8")
            if M_START in cur and M_END in cur:
                s = cur.index(M_START)
                e = cur.index(M_END) + len(M_END)
                new_txt = cur[:s] + block + cur[e:]
            else:
                new_txt = cur.rstrip() + "\n\n" + block + "\n"
            md.write_text(new_txt, encoding="utf-8", newline="\n")
            updated_count += 1
            print(f"[PINCITE] {dname}/{md.name} ({len(DRAFT_SPECS[md.name])} exhibits)")
    print(f"Wired primary pin-cite schedules into {updated_count} substantive drafts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
