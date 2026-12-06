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

HEADERS = {"User-Agent": "Mozilla/5.0 (publication-list updater; +https://github.com/aliyutankoali)"}

def get(url):
    import time
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            return urllib.request.urlopen(req, timeout=60).read()
        except Exception as e:
            print("Fetch failed (%s): %s" % (url, e))
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("could not fetch " + url)

def clean_name(n):
    return n.rsplit(" ", 1)[0] if n[-4:].isdigit() else n

def from_dblp():
    raw = get(f"https://dblp.org/pid/{DBLP_PID}.xml")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        print("DBLP did not return XML, first bytes:", raw[:200])
        return from_dblp_search()
    out = []
    for r in root.iter("r"):
        for n in r:
            g = lambda t: (n.findtext(t) or "").rstrip(".")
            venue = g("booktitle") or g("journal") or "Publication"
            out.append({
                "title": g("title"), "year": int(g("year") or 0),
                "authors": [clean_name(a.text) for a in n.iter("author")],
                "venue": "arXiv preprint" if venue == "CoRR" else venue,
                "link": g("ee"),
            })
    return out

def from_dblp_search():
    data = json.loads(get("https://dblp.org/search/publ/api?q=author:Aliyu_Tanko_Ali:&format=json&h=1000"))
    arr = lambda x: [] if x is None else x if isinstance(x, list) else [x]
    out = []
    for h in data["result"]["hits"].get("hit", []):
        i = h["info"]
        venue = ", ".join(arr(i.get("venue"))) or "Publication"
        out.append({
            "title": i.get("title", "").rstrip("."), "year": int(i.get("year", 0)),
            "authors": [clean_name(a["text"]) for a in arr(i.get("authors", {}).get("author"))],
            "venue": "arXiv preprint" if venue == "CoRR" else venue,
            "link": i.get("ee", ""),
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
