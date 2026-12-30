#!/usr/bin/env python3
"""
Post-Expansion Corpus Integrity Auditor — Prairie Metis Master Litigation
Validates:
1. Canonical Cuba-baseline directory skeleton & root documents
2. Vector shard schema uniformity (all 10-point Vector/Node Doctrine fields present)
3. Zero duplicate vector IDs & zero duplicate vector titles
4. 100% bidirectional linked_vectors symmetry (0 dangling, 0 asymmetric)
5. Zero false VERIFIED/AUTHENTICATED status claims without human sign-off
6. Exact SHA-256 verification of every source_artifact_hash against Immutable_Ledger/
7. Valid record_sha256 digest on every vector
8. Tier-2 actor sidecar relational_vector_ids validity
9. Strict Unix LF check on all text files (excluding raw captured HTML/binaries in Immutable_Ledger/)
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
REQUIRED_DIRS = [
    ".antigravity/agents", ".antigravity/datasets", ".antigravity/knowledge/vector-index",
    ".antigravity/rules", ".antigravity/skills", ".antigravity/templates",
    ".antigravity/tools", ".antigravity/workflows",
    ".github/ISSUE_TEMPLATE", ".github/workflows",
    "00_Master_Knowledge_Base", "01_Pleadings_and_Complaints",
    "02_Discovery_and_Evidentiary", "03_Evidentiary_Exhibits/Immutable_Ledger",
    "04_Motions_and_Briefs", "05_International_Tribunals",
    "07_Strategic_Doctrines_and_Red_Team", "08_Trial_and_Appellate_Prep",
    "09_Enforcement_and_Restitution", "99_Archives_and_Manifests", "VERIFICATION_KEYS",
]
REQUIRED_ROOT = [
    "README.md", "MANIFESTO.md", "GOVERNANCE.md", "CONTRIBUTING.md", "SECURITY.md",
    "LICENSE.md", "Master_Armory_Manifest.md", "Expansion_and_Audit_Log.md",
    "Master_Chain_of_Custody_Log.md", ".gitignore", ".gitattributes",
    "The_418-Year_Colonization_and_Subjugation_Thesis.md",
    "Bill_C-39_Retroactive_Genealogy_Compendium.md",
    "EXPANSION_PLAN.md",
]
REQUIRED_VEC_FIELDS = [
    "vector_id", "vector_name", "historical_date", "year_start", "year_end",
    "era", "category", "description", "actors_implicated", "follow_the_money",
    "motive_and_quid_pro_quo", "beneficiaries_and_dispossessed",
    "primary_source", "corroborating_sources", "source_families",
    "bluebook_mcgill_citation", "evidentiary_hooks", "linked_vectors",
    "source_artifact_id", "source_artifact_hash",
    "supporting_artifact_ids", "supporting_artifact_hashes", "record_sha256",
    "status", "traceability_tier", "verification_agent",
    "verification_authority", "hardened_date",
]


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Structure
    for d in REQUIRED_DIRS:
        if not (REPO_ROOT / d).is_dir():
            errors.append(f"MISSING DIR: {d}")
    for rf in REQUIRED_ROOT:
        if not (REPO_ROOT / rf).is_file():
            errors.append(f"MISSING ROOT FILE: {rf}")

    # 2. Load ledger index (for supporting_artifact_hashes verification) + shards
    ledger_dir = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
    ledger_index: dict[str, tuple[Path, str]] = {}
    for mp in sorted(ledger_dir.glob("*.meta.json")):
        if mp.name.endswith("_FAILED.meta.json"):
            continue
        meta = json.loads(mp.read_text(encoding="utf-8"))
        lid = (meta.get("source_id") or meta.get("artifact_id") or "").replace("_", "-").strip()
        lfn = (meta.get("artifact_filename") or meta.get("filename") or "").strip()
        if lid and lfn:
            ledger_index[lid] = (ledger_dir / lfn, (meta.get("sha256") or "").strip())

    vdir = REPO_ROOT / ".antigravity" / "knowledge" / "vector-index"
    all_vecs: dict[str, dict] = {}
    names_seen: dict[str, str] = {}
    bound_artifacts: set[str] = set()
    shards = sorted(vdir.glob("vectors-*.yaml"))
    for sp in shards:
        data = yaml.safe_load(sp.read_text(encoding="utf-8"))
        vecs = data["vector_index"]["vectors"]
        for vec in vecs:
            vid = vec.get("vector_id", "")
            if vid in all_vecs:
                errors.append(f"DUPLICATE ID: {vid} in {sp.name}")
            all_vecs[vid] = vec
            nm = vec.get("vector_name", "").strip().lower()
            if nm in names_seen:
                errors.append(f"DUPLICATE NAME: {vid} == {names_seen[nm]} ({nm})")
            names_seen[nm] = vid

            for fld in REQUIRED_VEC_FIELDS:
                if fld not in vec:
                    errors.append(f"MISSING FIELD {fld} in {vid}")
            if vec.get("status") not in {"PENDING_PRIMARY_SOURCE", "PUBLIC_CAPTURE_UNAUTHENTICATED"}:
                errors.append(f"INVALID STATUS {vec.get('status')} in {vid} (false VERIFIED blocked)")
            # Re-verify canonical record_sha256
            expected = hashlib.sha256(
                json.dumps({k: vec[k] for k in sorted(vec.keys()) if k != "record_sha256"}, sort_keys=True, ensure_ascii=False).encode("utf-8")
            ).hexdigest()
            if vec.get("record_sha256") != expected:
                errors.append(f"RECORD_SHA256 MISMATCH in {vid}")
            # Verify real artifact hash if present
            if vec.get("source_artifact_hash"):
                bound_artifacts.add(vec["source_artifact_id"])
                af = ledger_dir / vec["source_artifact_file"]
                if not af.exists():
                    errors.append(f"MISSING ARTIFACT FILE {af} for {vid}")
                else:
                    actual = hashlib.sha256(af.read_bytes()).hexdigest()
                    if actual != vec["source_artifact_hash"]:
                        errors.append(f"ARTIFACT HASH MISMATCH for {vid}")
            # Verify supporting_artifact_ids / supporting_artifact_hashes
            sup_ids = vec.get("supporting_artifact_ids") or []
            sup_hashes = vec.get("supporting_artifact_hashes") or {}
            if set(sup_ids) != set(sup_hashes.keys()):
                errors.append(f"SUPPORTING ARTIFACT KEY MISMATCH in {vid}")
            for sid in sup_ids:
                bound_artifacts.add(sid)
                if sid not in ledger_index:
                    errors.append(f"UNKNOWN SUPPORTING ARTIFACT {sid} in {vid}")
                else:
                    saf, exp_meta = ledger_index[sid]
                    if not saf.exists():
                        errors.append(f"MISSING SUPPORTING ARTIFACT FILE {saf} for {vid}")
                    else:
                        actual_s = hashlib.sha256(saf.read_bytes()).hexdigest()
                        if actual_s != sup_hashes.get(sid) or actual_s != exp_meta:
                            errors.append(f"SUPPORTING ARTIFACT HASH MISMATCH {sid} in {vid}")

    # 3. Bidirectional graph symmetry
    asym = 0
    dangling = 0
    for vid, vec in all_vecs.items():
        for t in vec.get("linked_vectors", []):
            if t not in all_vecs:
                dangling += 1
                errors.append(f"DANGLING LINK: {vid} -> {t}")
            elif vid not in all_vecs[t].get("linked_vectors", []):
                asym += 1
                errors.append(f"ASYMMETRIC LINK: {vid} -> {t}")

    # 4. Tier-2 sidecar check
    t2_path = REPO_ROOT / "00_Master_Knowledge_Base" / "actor_matrix_repository_documented_entities.yaml"
    if t2_path.exists():
        t2 = yaml.safe_load(t2_path.read_text(encoding="utf-8"))
        for ent in t2.get("entities", []):
            for rid in ent.get("relational_vector_ids", []):
                if rid not in all_vecs:
                    errors.append(f"TIER2 BROKEN LINK: {ent['entity']} -> {rid}")

    # 5. CRLF check on authored text files (exclude Immutable_Ledger raw captures & .git & backups)
    crlf_files = []
    for p in REPO_ROOT.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(REPO_ROOT).as_posix()
        if rel.startswith(".git/") or "Immutable_Ledger/" in rel or "pre_bolster_backup/" in rel:
            continue
        if p.suffix.lower() in {".md", ".yaml", ".yml", ".csv", ".py", ".txt", ".json"}:
            if b"\r\n" in p.read_bytes():
                crlf_files.append(rel)
    if crlf_files:
        errors.append(f"CRLF DETECTED IN {len(crlf_files)} FILES: {crlf_files[:10]}")

    # Summary stats
    edges = sum(len(v.get("linked_vectors", [])) for v in all_vecs.values()) // 2
    cap_n = sum(1 for v in all_vecs.values() if v.get("status") == "PUBLIC_CAPTURE_UNAUTHENTICATED")
    single_fam = sum(1 for v in all_vecs.values() if len(v.get("source_families", [])) < 2)
    if single_fam:
        warnings.append(f"{single_fam} vectors have <2 source families (flagged for Phase F/G corroboration)")

    orphans = sorted(set(ledger_index.keys()) - bound_artifacts)
    print("=== POST-EXPANSION AUDIT GATE ===")
    print(f"Shards: {len(shards)} | Vectors: {len(all_vecs)} | Edges: {edges}")
    print(f"Bound Ledger Artifacts: {len(bound_artifacts & set(ledger_index))} / {len(ledger_index)} | Orphans: {len(orphans)}")
    print(f"Status: PUBLIC_CAPTURE_UNAUTHENTICATED={cap_n} | PENDING_PRIMARY_SOURCE={len(all_vecs)-cap_n} | VERIFIED=0")
    print(f"Dangling links: {dangling} | Asymmetric links: {asym} | CRLF files: {len(crlf_files)}")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors[:40]:
        print(f"  [ERROR] {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
