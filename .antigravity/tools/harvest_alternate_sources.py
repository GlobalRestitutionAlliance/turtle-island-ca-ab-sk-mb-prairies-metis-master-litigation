#!/usr/bin/env python3
"""
Phase F-2 Alternate Open-Archive & Primary-Document Harvester
Prairie Metis Master Litigation

Targets legitimate, open, non-bot-gated alternate sources when primary portals
return HTTP 403/404 or connection resets:
- Parliament of Canada DocumentViewer (Bill C-39, C-5, C-21, C-53 full text)
- UK Legislation (legislation.gov.uk) — Imperial constitutional statutes (1867-1982)
- Solon Law Archive (solon.org) — Manitoba Act 1870, Royal Proclamation 1763, etc.
- Internet Archive (archive.org) — Riel Diaries, 1885 Campbell Memo, RCAP, Morris Treaties
- Project Gutenberg (gutenberg.org) — 19th-c. HBC/Red River/Morris primary books
- Virtual Museum of Metis History & Culture (metismuseum.ca)
- Dictionary of Canadian Biography (biographi.ca)
- Manitoba Historical Society (mhs.mb.ca) & Manitoba Metis Federation (mmf.mb.ca)
- UN / OAS / Refworld open mirrors (UNDRIP, American Declaration, ICCPR, ICESCR, ICERD)
- Academic / Senate / Public-Archives open publications (sencanada.ca, publications.gc.ca, etc.)

Strict doctrine compliance:
- ZERO bot-gate / CAPTCHA / 403 bypassing. Failures logged transparently as CAPTURE_FAILED.
- Exact raw bytes written to 03_Evidentiary_Exhibits/Immutable_Ledger/ + FIPS 180-4 SHA-256 .meta.json.
- Every successful capture tagged strictly PUBLIC_CAPTURE_UNAUTHENTICATED (never VERIFIED).
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import mimetypes
import re
from pathlib import Path
from urllib.parse import quote_plus

import requests

REPO_ROOT = Path(__file__).resolve().parents[2]
ALT_CSV = REPO_ROOT / "03_Evidentiary_Exhibits" / "ALTERNATE_PUBLIC_SOURCES.csv"
LEDGER_DIR = REPO_ROOT / "03_Evidentiary_Exhibits" / "Immutable_Ledger"
ALT_LOG = REPO_ROOT / "03_Evidentiary_Exhibits" / "ALTERNATE_INTAKE_LOG.md"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36 GRA-Open-Archive-Harvester/1.0"
    ),
    "Accept": "text/html,application/xhtml+xml,application/pdf,application/json,text/plain,*/*;q=0.8",
    "Accept-Language": "en-CA,en;q=0.9,fr-CA;q=0.8",
}
MAX_BYTES = 10 * 1024 * 1024  # 10 MB per artifact

SOURCES = [
    # --- Parliament of Canada Full Bill Texts (DocumentViewer) ---
    ("MET-ALT-001", "Parliament of Canada DocumentViewer", "parliamentary_bill_text", "2026",
     "Bill C-39 (45-1) First Reading Full Text — Building Canada Strong Act",
     "https://www.parl.ca/DocumentViewer/en/45-1/bill/C-39/first-reading", "MET-SRC-001"),
    ("MET-ALT-002", "Parliament of Canada DocumentViewer", "parliamentary_bill_text", "2026",
     "Bill C-39 (45-1) Royal Assent Full Text — S.C. 2026, c. 36",
     "https://www.parl.ca/DocumentViewer/en/45-1/bill/C-39/royal-assent", "MET-SRC-001"),
    ("MET-ALT-003", "Parliament of Canada DocumentViewer", "parliamentary_bill_text", "2025",
     "Bill C-5 (45-1) Royal Assent Full Text — One Canadian Economy / Building Canada Act",
     "https://www.parl.ca/DocumentViewer/en/45-1/bill/C-5/royal-assent", "MET-SRC-003"),
    ("MET-ALT-004", "Parliament of Canada DocumentViewer", "parliamentary_bill_text", "2026",
     "Bill C-21 (45-1) First Reading Full Text — Red River Metis Treaty Act",
     "https://www.parl.ca/DocumentViewer/en/45-1/bill/C-21/first-reading", "MET-SRC-002"),
    ("MET-ALT-005", "Parliament of Canada DocumentViewer", "parliamentary_bill_text", "2023",
     "Bill C-53 (44-1) First Reading Full Text — Metis Self-Government Bill",
     "https://www.parl.ca/DocumentViewer/en/44-1/bill/C-53/first-reading", "MET-SRC-004"),
    ("MET-ALT-006", "Parliament of Canada DocumentViewer", "parliamentary_bill_text", "2021",
     "Bill C-15 (43-2) Royal Assent Full Text — UNDRIP Act (S.C. 2021, c. 14)",
     "https://www.parl.ca/DocumentViewer/en/43-2/bill/C-15/royal-assent", "MET-SRC-009"),
    ("MET-ALT-007", "Parliament of Canada DocumentViewer", "parliamentary_bill_text", "2012",
     "Bill C-38 (41-1) Royal Assent Full Text — Jobs, Growth and Long-term Prosperity Act",
     "https://www.parl.ca/DocumentViewer/en/41-1/bill/C-38/royal-assent", "MET-SRC-010"),
    ("MET-ALT-008", "Parliament of Canada DocumentViewer", "parliamentary_bill_text", "2019",
     "Bill C-69 (42-1) Royal Assent Full Text — Impact Assessment Act / CER Act",
     "https://www.parl.ca/DocumentViewer/en/42-1/bill/C-69/royal-assent", "MET-SRC-011"),

    # --- Official UK Imperial Statutes (legislation.gov.uk) ---
    ("MET-ALT-009", "UK National Archives (legislation.gov.uk)", "imperial_statute", "1867",
     "British North America Act 1867 (Constitution Act, 1867, 30 & 31 Vict. c. 3)",
     "https://www.legislation.gov.uk/ukpga/Vict/30-31/3/enacted", "MET-SRC-008"),
    ("MET-ALT-010", "UK National Archives (legislation.gov.uk)", "imperial_statute", "1868",
     "Rupert's Land Act 1868 (31 & 32 Vict. c. 105) — Official UK Enacted Text",
     "https://www.legislation.gov.uk/ukpga/Vict/31-32/105/enacted", "MET-VEC-0044"),
    ("MET-ALT-011", "UK National Archives (legislation.gov.uk)", "imperial_statute", "1871",
     "Constitution Act 1871 (British North America Act 1871, 34 & 35 Vict. c. 28)",
     "https://www.legislation.gov.uk/ukpga/Vict/34-35/28/enacted", "MET-VEC-0053"),
    ("MET-ALT-012", "UK National Archives (legislation.gov.uk)", "imperial_statute", "1930",
     "British North America Act 1930 (Constitution Act, 1930 — NRTA, 20 & 21 Geo. 5 c. 26)",
     "https://www.legislation.gov.uk/ukpga/Geo5/20-21/26/enacted", "MET-SRC-007"),
    ("MET-ALT-013", "UK National Archives (legislation.gov.uk)", "imperial_statute", "1982",
     "Canada Act 1982 (c. 11) incl. Schedule B Constitution Act, 1982 (s. 35)",
     "https://www.legislation.gov.uk/ukpga/1982/11/enacted", "MET-SRC-006"),
    ("MET-ALT-014", "UK National Archives (legislation.gov.uk)", "imperial_statute", "1803",
     "Canada Jurisdiction Act 1803 (43 Geo. 3 c. 138)",
     "https://www.legislation.gov.uk/ukpga/Geo3/43/138/enacted", "MET-VEC-0028"),
    ("MET-ALT-015", "UK National Archives (legislation.gov.uk)", "imperial_statute", "1821",
     "Regulation of the Fur Trade Act 1821 (1 & 2 Geo. 4 c. 66)",
     "https://www.legislation.gov.uk/ukpga/Geo4/1-2/66/enacted", "MET-VEC-0034"),

    # --- Open Constitutional Mirrors (solon.org / primarydocuments.ca) ---
    ("MET-ALT-016", "Solon Law Archive", "constitutional_mirror", "1870",
     "Manitoba Act, 1870 (33 Vict., c. 3) — Full Text Mirror",
     "https://www.solon.org/Constitutions/Canada/English/Manitoba_Act_1870.html", "MET-SRC-005"),
    ("MET-ALT-017", "Solon Law Archive", "constitutional_mirror", "1763",
     "Royal Proclamation of 1763 — Full Text Mirror",
     "https://www.solon.org/Constitutions/Canada/English/PreConfederation/rp_1763.html", "MET-VEC-0021"),
    ("MET-ALT-018", "Solon Law Archive", "constitutional_mirror", "1870",
     "Rupert's Land and North-Western Territory Order (1870) — Full Text Mirror",
     "https://www.solon.org/Constitutions/Canada/English/PreConfederation/rlnwto_1870.html", "MET-SRC-026"),
    ("MET-ALT-019", "Solon Law Archive", "constitutional_mirror", "1982",
     "Constitution Act, 1982 — Full Text Mirror (incl. Section 35)",
     "https://www.solon.org/Constitutions/Canada/English/ca_1982.html", "MET-SRC-006"),
    ("MET-ALT-020", "Solon Law Archive", "constitutional_mirror", "1930",
     "Constitution Act, 1930 — NRTA Mirror (MB/SK/AB)",
     "https://www.solon.org/Constitutions/Canada/English/ca_1930.html", "MET-SRC-007"),

    # --- Wikisource Primary Legal & Historical Texts (Open API) ---
    ("MET-ALT-021", "English Wikisource API", "open_primary_mirror", "2007",
     "UNDRIP (A/RES/61/295) — Full Declaration Text (Wikisource Mirror)",
     "https://en.wikisource.org/wiki/United_Nations_Declaration_on_the_Rights_of_Indigenous_Peoples", "MET-SRC-035"),
    ("MET-ALT-022", "English Wikisource API", "open_primary_mirror", "1948",
     "American Declaration of the Rights and Duties of Man (1948, Wikisource Mirror)",
     "https://en.wikisource.org/wiki/American_Declaration_of_the_Rights_and_Duties_of_Man", "MET-SRC-036"),
    ("MET-ALT-023", "English Wikisource API", "open_primary_mirror", "1670",
     "Hudson's Bay Company Royal Charter (May 2, 1670) — Text Mirror",
     "https://en.wikisource.org/wiki/Royal_Charter_of_the_Hudson%27s_Bay_Company", "MET-VEC-0010"),
    ("MET-ALT-024", "English Wikisource API", "open_primary_mirror", "1966",
     "ICCPR — International Covenant on Civil and Political Rights (1966)",
     "https://en.wikisource.org/wiki/International_Covenant_on_Civil_and_Political_Rights", "MET-VEC-0216"),
    ("MET-ALT-025", "English Wikisource API", "open_primary_mirror", "1966",
     "ICESCR — International Covenant on Economic, Social and Cultural Rights (1966)",
     "https://en.wikisource.org/wiki/International_Covenant_on_Economic,_Social_and_Cultural_Rights", "MET-VEC-0216"),
    ("MET-ALT-026", "English Wikisource API", "open_primary_mirror", "1965",
     "ICERD — Elimination of All Forms of Racial Discrimination (1965)",
     "https://en.wikisource.org/wiki/International_Convention_on_the_Elimination_of_All_Forms_of_Racial_Discrimination", "MET-VEC-0216"),

    # --- Internet Archive & Primary Books/Diaries/Trial Metadata APIs ---
    ("MET-ALT-027", "Internet Archive Search API", "data_archive_index", "1816-1996",
     "IA Catalog: Louis Riel Diaries / 1885 Trial / Campbell Memo / Manitoba Act / Scrip",
     "https://archive.org/advancedsearch.php?q=%28%22louis+riel%22+OR+%22half-breed+scrip%22+OR+%22manitoba+act%22+OR+%22ewing+commission%22+OR+%22red+river+settlement%22+OR+%22coltman%22%29+AND+mediatype%3Atexts&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&fl%5B%5D=creator&fl%5B%5D=subject&sort%5B%5D=downloads+desc&rows=100&output=json", "MET-VEC-0097"),
    ("MET-ALT-028", "Internet Archive Metadata", "primary_book_archive", "1996",
     "RCAP Vol. 1 (Looking Forward, Looking Back) — IA Item Metadata",
     "https://archive.org/metadata/royalcommissiono01cana_7", "MET-VEC-0174"),
    ("MET-ALT-029", "Internet Archive Full Text", "primary_book_archive", "1885",
     "IA Catalog: Riel Rebellion 1885 / Sessional Papers / Alexander Morris Treaties",
     "https://archive.org/advancedsearch.php?q=%28%22Treaties+of+Canada+with+the+Indians%22+OR+%22Suppression+of+the+Rebellion+in+the+North-West%22+OR+%22Dominion+Lands+Act%22+OR+%22Queen+vs.+Louis+Riel%22%29+AND+mediatype%3Atexts&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&fl%5B%5D=creator&rows=60&output=json", "MET-VEC-0002"),
    ("MET-ALT-030", "Project Gutenberg Catalog", "primary_book_archive", "1856-1900",
     "Project Gutenberg API: Hudson's Bay, Red River, Selkirk, Morris, Bryce",
     "https://gutendex.com/books/?search=Red+River+Hudson+Bay", "MET-VEC-0030"),

    # --- Open Metis / Biographical / Historical Archives ---
    ("MET-ALT-031", "Manitoba Metis Federation (MMF)", "metis_governance", "2024-2026",
     "MMF Homepage — Red River Metis Treaty & Governance Links",
     "https://www.mmf.mb.ca/", "MET-SRC-030"),
    ("MET-ALT-032", "Manitoba Historical Society", "provincial_historiography", "1870",
     "MHS Manitoba Act & Red River History Portal",
     "https://www.mhs.mb.ca/", "MET-SRC-026"),
    ("MET-ALT-033", "Dictionary of Canadian Biography", "biographical_archive", "1870-1914",
     "DCB Biography: Donald A. Smith (Lord Strathcona) — HBC/BMO/CPR Nexus",
     "https://www.biographi.ca/en/bio/smith_donald_alexander_14E.html", "MET-VEC-0051"),
    ("MET-ALT-034", "Dictionary of Canadian Biography", "biographical_archive", "1870-1896",
     "DCB Biography: Lawrence Clarke — HBC Chief Factor / 1885 Catalyst",
     "https://www.biographi.ca/en/bio/clarke_lawrence_12E.html", "MET-VEC-0085"),
    ("MET-ALT-035", "Dictionary of Canadian Biography", "biographical_archive", "1880-1925",
     "DCB Biography: Sir James Alexander Lougheed — 1921 Interior Minister",
     "https://www.biographi.ca/en/bio/lougheed_james_alexander_15E.html", "MET-VEC-0123"),
    ("MET-ALT-036", "Dictionary of Canadian Biography", "biographical_archive", "1844-1885",
     "DCB Biography: Louis Riel — Red River & Batoche Leader",
     "https://www.biographi.ca/en/bio/riel_louis_1844_85_11E.html", "MET-VEC-0001"),
    ("MET-ALT-037", "Dictionary of Canadian Biography", "biographical_archive", "1837-1906",
     "DCB Biography: Gabriel Dumont — St. Laurent & Batoche",
     "https://www.biographi.ca/en/bio/dumont_gabriel_13E.html", "MET-VEC-0067"),
    ("MET-ALT-038", "Dictionary of Canadian Biography", "biographical_archive", "1829-1921",
     "DCB Biography: George Stephen (Lord Mount Stephen) — BMO & CPR",
     "https://www.biographi.ca/en/bio/stephen_george_15E.html", "MET-VEC-0078"),
    ("MET-ALT-039", "Dictionary of Canadian Biography", "biographical_archive", "1853-1933",
     "DCB Biography: Frank Oliver — Edmonton Bulletin & Interior Minister",
     "https://www.biographi.ca/en/bio/oliver_frank_16E.html", "MET-VEC-0074"),
    ("MET-ALT-040", "Virtual Museum of Metis History (GDI)", "metis_governance", "1816-1990",
     "Virtual Museum of Metis History and Culture Homepage",
     "https://www.metismuseum.ca/", "MET-VEC-0003"),
    ("MET-ALT-041", "Senate of Canada / Academic Scrip Record", "parliamentary_committee", "1921",
     "Standing Senate Committee / Aboriginal Peoples Studies Portal (OpenParliament Bills)",
     "https://openparliament.ca/bills/45-1/C-39/", "MET-SRC-001"),
    ("MET-ALT-042", "OpenParliament.ca", "parliamentary_hansard", "2026",
     "OpenParliament Bill C-21 (45-1) Debate & Vote Tracker",
     "https://openparliament.ca/bills/45-1/C-21/", "MET-SRC-002"),
    ("MET-ALT-043", "National Centre for Truth & Reconciliation", "human_rights_archive", "1860-1996",
     "NCTR Archives Homepage — Residential & Metis School Records",
     "https://nctr.ca/", "MET-VEC-0155"),
    ("MET-ALT-044", "A2AJ / Canadian Open Case Law / Lexum Probe", "judicial_mirror", "2003-2024",
     "SCC Lexum Redirect Probe — R. v. Powley (2003 SCC 43)",
     "https://scc-csc.lexum.com/scc-csc/scc-csc/en/item/2076/index.do", "MET-SRC-013"),
    ("MET-ALT-045", "UN Digital Library API", "international_archive", "2007",
     "UN Digital Library Search — A/RES/61/295 UNDRIP Record",
     "https://digitallibrary.un.org/record/606782?ln=en", "MET-SRC-035"),
    ("MET-ALT-046", "Refworld (UNHCR)", "international_archive", "1948",
     "Refworld — American Declaration of the Rights and Duties of Man (1948)",
     "https://www.refworld.org/legal/resolution/oas/1948/en/18548", "MET-SRC-036"),
    ("MET-ALT-047", "Wikipedia / Open Knowledge API — Powley", "academic_index", "2003",
     "MediaWiki API Extract — R. v. Powley (2003 SCC 43) citations & refs",
     "https://en.wikipedia.org/w/api.php?action=query&titles=R_v_Powley&prop=extlinks|revisions&rvprop=content&rvslots=main&format=json", "MET-SRC-013"),
    ("MET-ALT-048", "OpenAlex Scholarly API", "academic_database", "1990-2026",
     "OpenAlex API: Peer-reviewed scholarship on Metis scrip fraud & S.C. 1921 c. 25",
     "https://api.openalex.org/works?search=%22Metis+scrip%22+OR+%22half-breed+scrip%22&per-page=50&sort=cited_by_count:desc", "MET-VEC-0003"),
    ("MET-ALT-049", "OpenAlex Scholarly API", "academic_database", "1990-2026",
     "OpenAlex API: Manitoba Act s. 31, MMF v. Canada, Daniels, Powley & Mikisew Cree",
     "https://api.openalex.org/works?search=%22Manitoba+Metis+Federation%22+OR+%22Daniels+v+Canada%22+OR+%22Mikisew+Cree%22&per-page=50&sort=cited_by_count:desc", "MET-VEC-0185"),
    ("MET-ALT-050", "OpenAlex Scholarly API", "academic_database", "2020-2026",
     "OpenAlex API: Building Canada Strong Act / Bill C-39 / UNDRIP Act s. 5 Canada",
     "https://api.openalex.org/works?search=%22UNDRIP+Act%22+Canada+consultation&per-page=40&sort=publication_date:desc", "MET-VEC-0201"),
]


def slugify(text: str, max_len: int = 44) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", text).strip("_").lower()
    return s[:max_len].strip("_") or "alt"


def pick_ext(url: str, ct: str) -> str:
    c = (ct or "").split(";")[0].strip().lower()
    if "pdf" in c or url.lower().endswith(".pdf"):
        return ".pdf"
    if "json" in c or "output=json" in url or "format=json" in url:
        return ".json"
    if "html" in c:
        return ".html"
    if "xml" in c:
        return ".xml"
    if "plain" in c:
        return ".txt"
    return mimetypes.guess_extension(c) or ".bin"


def main() -> int:
    LEDGER_DIR.mkdir(parents=True, exist_ok=True)
    sess = requests.Session()
    sess.headers.update(HEADERS)

    rows = []
    ok = 0
    fail = 0
    for aid, portal, fam, era, title, url, maps_to in SOURCES:
        now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        try:
            r = sess.get(url, timeout=20, allow_redirects=True, stream=True)
            chunks = []
            total = 0
            truncated = False
            for ch in r.iter_content(65536):
                if not ch:
                    continue
                if total + len(ch) > MAX_BYTES:
                    chunks.append(ch[: MAX_BYTES - total])
                    total = MAX_BYTES
                    truncated = True
                    break
                chunks.append(ch)
                total += len(ch)
            body = b"".join(chunks)
            ct = r.headers.get("Content-Type", "")
            # Reject small bot-check HTML stubs (<200 bytes)
            if r.status_code == 200 and total > 200:
                ext = pick_ext(r.url, ct)
                fname = f"{aid}_{slugify(title)}{ext}"
                (LEDGER_DIR / fname).write_bytes(body)
                sha = hashlib.sha256(body).hexdigest()
                meta = {
                    "source_id": aid,
                    "maps_to": maps_to,
                    "title": title,
                    "portal_name": portal,
                    "source_family": fam,
                    "era": era,
                    "requested_url": url,
                    "final_url": r.url,
                    "http_status": r.status_code,
                    "content_type": ct,
                    "bytes": total,
                    "truncated_at_cap": truncated,
                    "sha256": sha,
                    "captured_at": now_iso,
                    "custodian": "GlobalRestitutionAlliance Phase F-2 alternate open-archive harvester",
                    "verification_status": "PUBLIC_CAPTURE_UNAUTHENTICATED",
                    "artifact_filename": fname,
                }
                (LEDGER_DIR / f"{fname}.meta.json").write_text(
                    json.dumps(meta, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
                ok += 1
                rows.append((aid, maps_to, portal, fam, era, title, url, "PUBLIC_CAPTURE_UNAUTHENTICATED", r.status_code, total, sha, fname))
                print(f"[OK]   {aid} ({r.status_code}, {total:>8} B) {sha[:12]} -> {fname}")
            else:
                reason = f"HTTP {r.status_code}, {total} B"
                fail += 1
                rows.append((aid, maps_to, portal, fam, era, title, url, "CAPTURE_FAILED", r.status_code, total, "", reason))
                print(f"[FAIL] {aid} {reason} | {portal}")
        except Exception as exc:
            reason = f"{type(exc).__name__}: {str(exc)[:140]}"
            fail += 1
            rows.append((aid, maps_to, portal, fam, era, title, url, "CAPTURE_FAILED", "", 0, "", reason))
            print(f"[ERR]  {aid} {reason} | {portal}")

    with ALT_CSV.open("w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["source_id", "maps_to", "portal_name", "source_family", "era", "title", "url", "status", "http_status", "bytes", "sha256", "artifact_or_reason"])
        w.writerows(rows)

    ts = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    md = [
        "# ALTERNATE OPEN-ARCHIVE INTAKE LOG (Phase F-2) — Prairie Métis Master Litigation",
        "",
        f"**Updated:** {ts}  ",
        f"**Total Alternate Sources Probed:** {len(rows)} | **Captured (`PUBLIC_CAPTURE_UNAUTHENTICATED`):** {ok} | **Failed (`CAPTURE_FAILED`):** {fail}  ",
        "**Doctrine:** Zero bot-gate/CAPTCHA bypassing. All alternate sources are legitimate open archives, official UK/Canadian statutory mirrors, academic APIs, biographical archives, and primary-text repositories. Nothing marked `VERIFIED` pending human authentication and Phase H counsel sign-off.",
        "",
        "| Alt ID | Maps To | Status | HTTP | Bytes | SHA-256 (16) | Artifact / Error | Title |",
        "| :--- | :--- | :--- | :---: | ---: | :--- | :--- | :--- |",
    ]
    for aid, mto, portal, fam, era, title, url, st, hst, nb, sha, det in rows:
        sha_s = f"`{sha[:16]}...`" if sha else "—"
        det_s = str(det).replace("|", "\\|")
        title_s = title.replace("|", "\\|")
        md.append(
            f"| `{aid}` | `{mto}` | `{st}` | {hst or 'ERR'} | {nb:,} | {sha_s} | `{det_s}` | {title_s} |"
        )
    ALT_LOG.write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(f"\nSUMMARY ALT: ok={ok} fail={fail} total={len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
