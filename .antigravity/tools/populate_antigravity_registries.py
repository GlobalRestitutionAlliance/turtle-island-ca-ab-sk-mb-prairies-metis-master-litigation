#!/usr/bin/env python3
"""
Populate .antigravity/{agents,skills,datasets,rules,templates,workflows,tools} registries
for Prairie Metis Master Litigation — honest ACTIVE_SCAFFOLD counts matching files on disk.
Zero fake 'deployed' claims; strict Unix LF output.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
AG = REPO_ROOT / ".antigravity"
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

AGENTS = [
    ("agent-forum-and-compliance-tracker", "Track legal-forum pathways, UNDRIP/ICCPR/ICESCR compliance, and Prairie Metis claims against Canada."),
    ("agent-archives-and-source-digger", "Survey LAC RG 15/10/13/18, HBCA, MB/SK/AB archives, and SCC records; feed Phase F capture queue."),
    ("agent-bill-c39-omnibus-monitor", "Track S.C. 2026, c. 36 (Bill C-39), Major Projects Office OICs, CNWA exemptions, and Canada Gazette notices."),
    ("agent-ruperts-land-hbc-charter", "Analyze 1670 HBC Royal Charter, Treaty of Utrecht, 1811 Selkirk Grant, 1863 IFS buyout, and 1869 Deed of Surrender."),
    ("agent-manitoba-act-sec31-32", "Audit Manitoba Act 1870 ss. 22-23, 30-32 breaches, 15-year delay records, and MMF v. Canada (2013 SCC 14)."),
    ("agent-scrip-rg15-forensics", "Examine LAC RG 15 Manitoba & North-West Half-Breed Scrip registers, discounts, POAs, and impersonation cases."),
    ("agent-1921-criminal-code-immunity", "Trace R. v. Richard Secord, Flora Taylor testimony, Lougheed/Turriff nexus, and S.C. 1921, c. 25, s. 20."),
    ("agent-bmo-cpr-capital-axis", "Map Cluster A interlocks across Bank of Montreal, HBC, Donald Smith, George Stephen, CPR ($25M+25M ac), and CPKC."),
    ("agent-dominion-lands-road-allowance", "Track DLA 1872/1879 surveys, river-lot erasure, colonization companies, PFRA Ste. Madeleine, and Rooster Town."),
    ("agent-1885-batoche-and-trials", "Document 1885 resistance, Lawrence Clarke, Duck Lake, Batoche, Regina Riel trial, and Battleford 8 executions."),
    ("agent-nwmp-rcmp-pass-system", "Index 1873 NWMP, 1885 pass system, RCMP surveillance of James Brady & Malcolm Norris, and ATIA releases."),
    ("agent-church-boarding-schools", "Audit Oblate/Grey Nun/diocesan archives, Ile-a-la-Crosse 2026 settlement, Camperville, Beauval, Lac La Biche."),
    ("agent-sixties-scoop-child-welfare", "Track provincial child-welfare removals, Brown v. Canada exclusion of Metis, and Bill C-92 (2024 SCC 5)."),
    ("agent-alberta-settlements-nrta", "Analyze 1930 NRTA, 1934 Ewing Commission, 1938 Betterment Act (4 dissolved colonies), 1990 MSA & Cunningham."),
    ("agent-powley-harvesting-genealogy", "Evaluate Powley 10-part community proofs, Goodon vs. Hirsekorn, and parish/Michif genealogical evidence."),
    ("agent-limitations-declaratory-relief", "Apply MMF (2013), Shot Both Sides (2024), Lameman (2008), and fraudulent-concealment/Torrens doctrines."),
    ("agent-daniels-s91-24-fiscal", "Map post-Daniels (2016 SCC 12) s. 91(24) federal jurisdiction, spending gaps, and Bill C-21 vs. C-53."),
    ("agent-haida-mikisew-consultation", "Distinguish Mikisew Cree (2018) legislative immunity from Haida (2004) executive OIC/permit challenges."),
    ("agent-prairie-energy-pipelines", "Track oil sands (Suncor/Syncrude/Imperial Kearl), Enbridge Line 3, TMX, and cumulative watershed impacts."),
    ("agent-hydro-uranium-potash-grid", "Monitor Manitoba Hydro, SaskPower, Cameco/Orano/NexGen uranium (CNSC delegation), and Nutrien/BHP potash."),
    ("agent-iachr-oas-declaration", "Prepare American Declaration (1948) IACHR petition compliance; enforce non-IACtHR candor guardrail."),
    ("agent-un-cerd-hrc-srip-oecd", "Draft UN SRIP Urgent Appeals, CERD Early Warning, ICCPR/ICESCR shadow reports, and OECD NCP templates."),
    ("agent-forensic-valuation-trust", "Maintain UNQUANTIFIED discipline; design sensitivity-banded economic models and community-ratified trusts."),
    ("agent-redteam-defamation-guard", "Run adversarial Crown/corporate defense audits, intra-Metis mandate checks, and formal-register QC."),
]

SKILLS = [
    ("skill-retroactive-genealogy", "Trace modern legislation backward to colonial statutory/charter predecessors."),
    ("skill-bill-c39-clause-mapping", "Map S.C. 2026, c. 36 omnibus amendments across IAA/BCA/CER/CNSC/CNWA/SARA/Fisheries/CLC."),
    ("skill-legisinfo-velocity-audit", "Compute verified parliamentary calendar-day velocity differentials from hashed parl.ca HTML."),
    ("skill-hbc-charter-analysis", "Deconstruct 1670 Royal Charter and 1869 Deed of Surrender sovereign-fiction terms."),
    ("skill-manitoba-act-s31-audit", "Audit s. 31/32 allotment delay records against MMF v. Canada (2013 SCC 14)."),
    ("skill-scrip-discount-sampling", "Design unbiased statistical sampling over LAC RG 15 scrip ledgers."),
    ("skill-poa-fraud-pattern-detection", "Identify undated 'X'-mark assignments, impersonation, and notary concentration patterns."),
    ("skill-1921-limitation-forensics", "Analyze S.C. 1921, c. 25, s. 20 retroactive bar and equitable tolling implications."),
    ("skill-corporate-lineage-tracing", "Trace historical HBC/BMO/CPR/Union Bank/Imperial Bank entities to modern successors."),
    ("skill-follow-the-money-mapping", "Document funding origins, instruments, subsidies, spreads, and custody chains."),
    ("skill-beneficiary-matrix-analysis", "Construct explicit winners, losers, and successor-beneficiary schedules per vector."),
    ("skill-bidirectional-graph-wiring", "Enforce 100% symmetric linked_vectors edges across YAML vector shards."),
    ("skill-timeline-regeneration", "Regenerate forward (1608-2026) and retroactive (2026-1608) timelines automatically."),
    ("skill-actor-node-classification", "Extract and categorize Tier-1/Tier-2 actor nodes with occurrence counts and spans."),
    ("skill-source-family-corroboration", "Flag single-family claims pending cross-family archival/judicial corroboration."),
    ("skill-sha256-sidecar-ingestion", "Capture public sources with raw-byte SHA-256 and full HTTP provenance .meta.json."),
    ("skill-manifest-parity-check", "Verify VERIFICATION_KEYS/sha256_manifest.txt with strict LF and zero drift."),
    ("skill-cea-authentication-triage", "Map Canada Evidence Act ss. 17-30, 35, 39 rules to exhibit authentication gates."),
    ("skill-oral-history-protocol", "Prepare Delgamuukw/Powley-compliant Elder testimony and Michif translation workflows."),
    ("skill-powley-10-part-matrix", "Test historic community claims against all 10 Powley criteria + Goodon/Hirsekorn."),
    ("skill-mikisew-executive-routing", "Route Bill C-39 challenges to executive OIC/permit stages avoiding legislative immunity."),
    ("skill-undrip-s5-alignment-check", "Evaluate federal bills/actions against UNDRIP Act s. 5 co-development mandates."),
    ("skill-rjr-macdonald-injunction", "Structure serious-issue, irreparable-harm, and balance-of-convenience filings."),
    ("skill-shot-both-sides-declaration", "Draft non-statute-barred declaratory relief prayers post-2024 SCC 12."),
    ("skill-atia-foip-schedule-drafting", "Draft targeted ATIA/FOIP schedules severing s. 69/s. 39 Cabinet confidences."),
    ("skill-irssa-exclusion-audit", "Verify school/hostel exclusion status relative to 2006 IRSSA, 2019 Day Schools, 2026 Ile-a-la-Crosse."),
    ("skill-cumulative-effects-mapping", "Compile linear-corridor, tailings, hydro, and habitat fragmentation impacts."),
    ("skill-iachr-admissibility-check", "Audit American Declaration grounds, exhaustion exceptions, and 6-month timeliness."),
    ("skill-un-cerd-ewua-drafting", "Draft ICERD Early Warning/Urgent Action submissions and SRIP appeals."),
    ("skill-oecd-ncp-instance-framing", "Assess corporate due-diligence evidence prior to NCP specific-instance filings."),
    ("skill-class-certification-matrix", "Map MB/SK/AB Class Proceedings Act commonality and non-overlap carve-outs."),
    ("skill-adverse-precedent-candor", "Force explicit briefing of Mikisew, Blais, Lameman, Hirsekorn, Torrens defenses."),
    ("skill-intra-metis-mandate-check", "Verify governance authorization boundaries across MMF/MN-S/Otipemisiwak/MNO/MSGC."),
    ("skill-first-nations-overlap-review", "Frame shared-coexistence rights respecting Treaty 1-11 First Nations objections."),
    ("skill-formal-legal-register-lint", "Enforce formal legal phrasing free of slogans across all pleadings and briefs."),
    ("skill-docx-counsel-bundle-build", "Compile counsel-gated Markdown filings into formatted DOCX review bundles."),
]

DATASETS = {
    "federal-archives-lac.yaml": ("Library and Archives Canada (Federal Holdings)", [
        "RG 15 — Department of the Interior (Series D-II-8-b/c Half-Breed Scrip, Dominion Lands, Rebellion Losses)",
        "RG 10 — Indian Affairs (Treaties 1-11 adhesions, Treaty withdrawals, Pass System memos)",
        "RG 13 — Department of Justice (1885 Regina/Battleford trial & execution files)",
        "RG 18 — NWMP/RCMP Historical Records & Security Service files",
        "RG 2 — Privy Council Orders-in-Council (1870-2026)",
        "MG 26 A — Sir John A. Macdonald Papers",
    ]),
    "provincial-archives-prairies.yaml": ("MB, SK & AB Provincial Archives", [
        "Archives of Manitoba — Council of Assiniboia, PFRA Ste. Madeleine, Rooster Town, Land Titles",
        "Provincial Archives of Saskatchewan — Batoche, Treaty 10, Northern SK, SK Mines/Forestry",
        "Provincial Archives of Alberta — Ewing Commission (1934-36), Betterment Act OICs, Edmonton Land Titles",
    ]),
    "corporate-banking-rail-archives.yaml": ("Corporate, Banking & Railway Successor Archives", [
        "Hudson's Bay Company Archives (Archives of Manitoba) — A.1, B.239, B.49, E.16, 1869 Deed ledgers",
        "BMO Historical Archives — Bank of Montreal & Merchants Bank records (1878-1925)",
        "CPKC Corporate Archives — CPR 1880-1890 syndicate, southern reroute, troop transport, CNWL",
        "RBC & CIBC Historical Archives — Union Bank, Bank of Commerce, Imperial Bank mortgage/rail records",
    ]),
    "church-residential-school-archives.yaml": ("Religious & Residential/Boarding School Archives", [
        "Oblates of Mary Immaculate / Grey Nuns / Archdiocese of St. Boniface",
        "Dioceses of St. Albert / Prince Albert / Grouard-McLennan",
        "National Centre for Truth and Reconciliation (NCTR, University of Manitoba)",
        "Ile-a-la-Crosse Settlement Portal (MET-SRC-034, captured)",
    ]),
    "judicial-scc-canlii.yaml": ("Judicial Decisions & Parliamentary Portals", [
        "Parliament of Canada LEGISinfo (MET-SRC-001..004, captured!)",
        "Supreme Court of Canada Decisions Database (decisions.scc-csc.ca — manual capture pending)",
        "Department of Justice Consolidated Acts (laws-lois.justice.gc.ca — manual capture pending)",
        "CanLII Provincial & Appellate Courts (MBPC, MBKB, SKKB, ABCA, FC, FCA)",
    ]),
    "metis-governance-records.yaml": ("Metis Governance & Oral-History Institutions", [
        "Manitoba Metis Federation (MMF) — Red River Metis Treaty & historic archives",
        "Metis National Council (MNC) — MET-SRC-031 (captured)",
        "Metis Nation of Ontario (MNO) — MET-SRC-032 (captured)",
        "Otipemisiwak Metis Government (MNA) — MET-SRC-033 (captured)",
        "Metis Nation—Saskatchewan (MN-S) & Gabriel Dumont Institute",
        "Metis Settlements General Council (MSGC) — Alberta 8 Settlements",
    ]),
    "international-un-oas.yaml": ("International Human Rights & Treaty-Body Repositories", [
        "UN OHCHR — UNDRIP (A/RES/61/295), CERD, HRC (ICCPR), CESCR (ICESCR), SRIP",
        "OAS / IACHR — American Declaration of the Rights and Duties of Man (1948)",
        "OECD Guidelines National Contact Point (Canada) Specific Instances Database",
    ]),
}

RULES = {
    "engagement-rules.yaml": {
        "rule_set": "engagement-rules",
        "status": "BINDING",
        "rules": [
            "Formal legal register mandatory in all pleadings, briefs, dossiers, and dashboards.",
            "No autonomous subagent spawning where prohibited by host workspace rules.",
            "User-direct confirmation required before any GitHub visibility change, license change, or destructive operation.",
            "Account separation: GlobalRestitutionAlliance repos pushed only with GRA credentials.",
        ],
    },
    "evidentiary-doctrine.yaml": {
        "rule_set": "evidentiary-doctrine",
        "status": "BINDING",
        "rules": [
            "NO_FABRICATION: Never invent citations, docket numbers, archival IDs, quotes, or dollar figures.",
            "NO_VERIFIED_WITHOUT_LOCAL_HASHED_ARTIFACT_AND_COUNSEL_SIGN_OFF.",
            "Separate record_sha256 from source_artifact_hash (null unless local file exists and hashes cleanly).",
            "Restitution pool remains strictly UNQUANTIFIED pending vetted forensic-economic methodology.",
            "Backup before overwriting existing repo files (99_Archives_and_Manifests/pre_bolster_backup/).",
        ],
    },
    "escalation-protocols.yaml": {
        "rule_set": "escalation-protocols",
        "status": "BINDING",
        "rules": [
            "Escalate to qualified Canadian counsel (Phase H) prior to any filing, external reliance, or demand letter.",
            "Escalate any naming of living individuals or private corporations for defamation/accuracy review.",
            "Escalate any claim of representing a Metis government for written governance mandate verification.",
            "Escalate any conflict involving First Nations Treaty 1-11 overlaps for diplomatic review.",
        ],
    },
    "ethical-guardrails.yaml": {
        "rule_set": "ethical-guardrails",
        "status": "BINDING",
        "rules": [
            "Trauma-informed handling of residential/boarding school, Sixties Scoop, and MMIWG evidence.",
            "Zero publication of private claimant PII, medical files, or privileged communications in public repos.",
            "Mandatory adverse-precedent candor (Mikisew Cree 2018, Blais 2003, Lameman 2008, Hirsekorn 2013).",
            "Respect Indigenous data sovereignty and OCAP/OCAS principles for community oral histories.",
        ],
    },
}

TEMPLATES = [
    ("federal-court-judicial-review.yaml", "Federal Court s. 18.1 Judicial Review Template (Bill C-39 Executive Action)"),
    ("declaratory-statement-of-claim.yaml", "Constitutional Declaratory Statement of Claim (MMF / Shot Both Sides)"),
    ("class-action-statement-of-claim.yaml", "Class Proceedings Statement of Claim (Scrip / Excluded Schools)"),
    ("atia-foip-request.yaml", "ATIA / Provincial FOIP Production Request Template"),
    ("iachr-american-declaration-petition.yaml", "IACHR Petition Template (American Declaration 1948 — Non-IACtHR)"),
    ("bill-c39-amendment-clause.yaml", "Targeted Statutory Amendment Clause Template (S.C. 2026, c. 36)"),
]

WORKFLOWS = [
    ("retroactive-genealogy-pipeline.yaml", "Bill C-39 (2026) -> 1608 retroactive statutory/actor tracing workflow"),
    ("phase-f-public-evidence-harvest.yaml", "Public source harvest, FIPS 180-4 SHA-256 hashing, .meta.json sidecar logging"),
    ("corpus-matrix-regeneration.yaml", "Build shards, enforce bidirectional graph, emit timelines/actors/14 crosswalks"),
    ("counsel-gated-docx-compilation.yaml", "Compile formal-register MD filings to DOCX review bundles"),
    ("post-expansion-audit-gate.yaml", "Validate schema, zero dupes, 100% link symmetry, zero drift sha256_manifest.txt"),
]

TOOLS = [
    ("harvest_public_sources.py", "Phase F live HTTP harvester with FIPS 180-4 SHA-256 sidecars and failure logging"),
    ("build_corpus_matrices.py", "Builds 240-vector shards, timelines, actor matrix (707 nodes), and 14 crosswalks"),
    ("generate_docx_bundle.py", "Converts all formal-register Markdown filings (01-07) into formatted DOCX bundles"),
    ("populate_antigravity_registries.py", "Emits honest ACTIVE_SCAFFOLD registries for agents/skills/datasets/rules/templates/workflows"),
    ("audit_corpus_integrity.py", "Comprehensive post-expansion audit (schema, links, dupes, hashes, LF, fabrication scan)"),
    ("refresh_sha256_manifest.py", "Regenerates VERIFICATION_KEYS/sha256_manifest.txt in strict Unix LF format"),
]


def write_yaml(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8", newline="\n")


def main() -> int:
    # Agents
    ag_reg = []
    for aid, scope in AGENTS:
        write_yaml(AG / "agents" / f"{aid}.yaml", {
            "id": aid,
            "campaign": "turtle-island-ca-ab-sk-mb-prairies-metis-master-litigation",
            "status": "ACTIVE_SCAFFOLD",
            "scope": scope,
            "verification_gate": "Phase H qualified counsel review required before external legal reliance",
            "generated_at": NOW,
        })
        ag_reg.append({"id": aid, "status": "ACTIVE_SCAFFOLD", "scope": scope, "spec_file": f"{aid}.yaml"})
    write_yaml(AG / "agents" / "agent-registry.yaml", {
        "campaign": "turtle-island-ca-ab-sk-mb-prairies-metis-master-litigation",
        "generated_at": NOW,
        "count": len(ag_reg),
        "status_note": "All entries ACTIVE_SCAFFOLD; honest count matching YAML spec files on disk.",
        "agents": ag_reg,
    })

    # Skills
    sk_reg = []
    for sid, desc in SKILLS:
        write_yaml(AG / "skills" / f"{sid}.yaml", {
            "id": sid,
            "campaign": "turtle-island-ca-ab-sk-mb-prairies-metis-master-litigation",
            "status": "ACTIVE_SCAFFOLD",
            "description": desc,
            "generated_at": NOW,
        })
        sk_reg.append({"id": sid, "status": "ACTIVE_SCAFFOLD", "description": desc, "spec_file": f"{sid}.yaml"})
    write_yaml(AG / "skills" / "skill-registry.yaml", {
        "campaign": "turtle-island-ca-ab-sk-mb-prairies-metis-master-litigation",
        "generated_at": NOW,
        "count": len(sk_reg),
        "status_note": "All entries ACTIVE_SCAFFOLD; honest count matching YAML spec files on disk.",
        "skills": sk_reg,
    })

    # Datasets
    ds_reg = []
    for fname, (title, holdings) in DATASETS.items():
        write_yaml(AG / "datasets" / fname, {"title": title, "status": "SEED_REGISTRY", "holdings": holdings, "generated_at": NOW})
        ds_reg.append({"file": fname, "title": title, "holdings_count": len(holdings)})
    write_yaml(AG / "datasets" / "dataset-registry.yaml", {"generated_at": NOW, "count": len(ds_reg), "datasets": ds_reg})

    # Rules
    for fname, data in RULES.items():
        write_yaml(AG / "rules" / fname, data)

    # Templates
    tpl_reg = []
    for fname, title in TEMPLATES:
        write_yaml(AG / "templates" / fname, {"template": fname, "title": title, "status": "SCAFFOLD", "counsel_gate": "Phase H required", "generated_at": NOW})
        tpl_reg.append({"file": fname, "title": title, "status": "SCAFFOLD"})
    write_yaml(AG / "templates" / "template-registry.yaml", {"generated_at": NOW, "count": len(tpl_reg), "templates": tpl_reg})

    # Workflows
    wf_reg = []
    for fname, desc in WORKFLOWS:
        write_yaml(AG / "workflows" / fname, {"workflow": fname, "description": desc, "status": "ACTIVE_SCAFFOLD", "generated_at": NOW})
        wf_reg.append({"file": fname, "description": desc, "status": "ACTIVE_SCAFFOLD"})
    write_yaml(AG / "workflows" / "workflow-registry.yaml", {"generated_at": NOW, "count": len(wf_reg), "workflows": wf_reg})

    # Tool registry
    write_yaml(AG / "tools" / "tool-registry.yaml", {
        "generated_at": NOW,
        "count": len(TOOLS),
        "tools": [{"file": f, "description": d, "status": "ACTIVE_RUNNABLE"} for f, d in TOOLS],
    })

    print(f"Populated: agents={len(ag_reg)}, skills={len(sk_reg)}, datasets={len(ds_reg)}, rules={len(RULES)}, templates={len(tpl_reg)}, workflows={len(wf_reg)}, tools={len(TOOLS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
