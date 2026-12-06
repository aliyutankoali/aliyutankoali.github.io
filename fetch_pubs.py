"""Builds publications.json from Google Scholar (falls back to DBLP if Scholar blocks us)."""
import json, urllib.request, xml.etree.ElementTree as ET

SCHOLAR_ID = "p_cA6t0AAAAJ"
DBLP_PID = "260/5694"

def from_scholar():
    from scholarly import scholarly
    author = scholarly.fill(scholarly.search_author_id(SCHOLAR_ID), sections=["publications"])
    out = []
    for p in author["publications"]:
        b = p["bib"]
        raw = b.get("author", "")
        authors = [a.strip() for a in raw.replace(" and ", ", ").split(",") if a.strip()]
        out.append({
            "title": b.get("title", "").rstrip("."),
            "year": int(b.get("pub_year", 0) or 0),
            "authors": authors,
            "venue": b.get("citation", "") or "Publication",
            "link": f"https://scholar.google.com/citations?view_op=view_citation&user={SCHOLAR_ID}"
                    f"&citation_for_view={SCHOLAR_ID}:{p.get('author_pub_id', '').split(':')[-1]}",
        })
    return out

def from_dblp():
    xml = urllib.request.urlopen(f"https://dblp.org/pid/{DBLP_PID}.xml", timeout=60).read()
    out = []
    for r in ET.fromstring(xml).iter("r"):
        for n in r:
            g = lambda t: (n.findtext(t) or "").rstrip(".")
            venue = g("booktitle") or g("journal") or "Publication"
            out.append({
                "title": g("title"), "year": int(g("year") or 0),
                "authors": [a.text.rsplit(" ", 1)[0] if a.text[-4:].isdigit() else a.text for a in n.iter("author")],
                "venue": "arXiv preprint" if venue == "CoRR" else venue,
                "link": g("ee"),
            })
    return out

try:
    pubs = from_scholar()
    if not pubs: raise RuntimeError("Scholar returned nothing")
    print("Using Google Scholar:", len(pubs))
except Exception as e:
    print("Scholar failed (%s); using DBLP" % e)
    pubs = from_dblp()

pubs = sorted([p for p in pubs if p["title"]], key=lambda p: -p["year"])
json.dump(pubs, open("publications.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Wrote", len(pubs), "publications")
