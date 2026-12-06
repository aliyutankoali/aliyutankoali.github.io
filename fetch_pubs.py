"""Builds publications.json (Google Scholar first, then DBLP and its mirrors)."""
import json, os, sys, time, urllib.request, xml.etree.ElementTree as ET

SCHOLAR_ID = "p_cA6t0AAAAJ"
DBLP_PID = "260/5694"
DBLP_HOSTS = ["https://dblp.org", "https://dblp.uni-trier.de", "https://dblp.dagstuhl.de"]
# Deliberately NOT a browser-like User-Agent: bot filters challenge anything that says "Mozilla".
HEADERS = {"User-Agent": "publication-list-updater/1.0 (personal academic website)"}

def get(url, tries=2):
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60).read()
        except Exception as e:
            print("  fetch failed:", url, e)
            time.sleep(4 * (i + 1))
    return None

def clean_name(n):
    return n.rsplit(" ", 1)[0] if n[-4:].isdigit() else n

def venue_of(v):
    return "arXiv preprint" if v == "CoRR" else (v or "Publication")

def from_scholar():
    from scholarly import scholarly
    author = scholarly.fill(scholarly.search_author_id(SCHOLAR_ID), sections=["publications"])
    out = []
    for p in author["publications"]:
        b = p["bib"]
        authors = [a.strip() for a in b.get("author", "").replace(" and ", ", ").split(",") if a.strip()]
        out.append({
            "title": b.get("title", "").rstrip("."), "year": int(b.get("pub_year", 0) or 0),
            "authors": authors, "venue": b.get("citation", "") or "Publication",
            "link": f"https://scholar.google.com/citations?view_op=view_citation&user={SCHOLAR_ID}"
                    f"&citation_for_view={SCHOLAR_ID}:{p.get('author_pub_id', '').split(':')[-1]}",
        })
    return out

def from_dblp():
    for host in DBLP_HOSTS:
        print("Trying", host)
        raw = get(f"{host}/pid/{DBLP_PID}.xml")
        if not raw:
            continue
        try:
            root = ET.fromstring(raw)
        except ET.ParseError:
            print("  not XML, first bytes:", raw[:120])
            continue
        out = []
        for r in root.iter("r"):
            for n in r:
                g = lambda t: (n.findtext(t) or "").rstrip(".")
                out.append({"title": g("title"), "year": int(g("year") or 0),
                            "authors": [clean_name(a.text) for a in n.iter("author")],
                            "venue": venue_of(g("booktitle") or g("journal")), "link": g("ee")})
        if out:
            print("  OK via", host)
            return out
    return []

pubs = []
try:
    pubs = from_scholar()
    print("Using Google Scholar:", len(pubs))
except Exception as e:
    print("Scholar failed:", e)
if not pubs:
    pubs = from_dblp()

pubs = sorted([p for p in pubs if p["title"]], key=lambda p: -p["year"])
if not pubs:
    print("No source worked; keeping the existing publications.json (if any).")
    sys.exit(0)
json.dump(pubs, open("publications.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Wrote", len(pubs), "publications")
