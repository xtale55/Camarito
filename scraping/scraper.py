"""
Open-source web scraper for shrimp aquaculture water quality literature.
Sources: Europe PMC, NCBI PubMed, Crossref, DOAJ, FAO, PLOS, Frontiers, Embrapa.
"""
import json
import re
import time
import urllib.parse
from pathlib import Path
import requests
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (X11; Linux x86_64; rv:125.0) Gecko/20100101 Firefox/125.0 ResearchBot/1.0"
HEADERS = {"User-Agent": UA, "Accept": "application/json, text/html, */*"}
OUT = Path("/home/user/Camarito/scraping/output")
OUT.mkdir(parents=True, exist_ok=True)

# Search queries per topic — bilingual
QUERIES = {
    "physicochemical": [
        "shrimp pond dissolved oxygen water quality",
        "Litopenaeus vannamei pH alkalinity",
        "shrimp culture temperature salinity",
        "carcinicultura qualidade agua parametros",
    ],
    "nitrogen": [
        "ammonia toxicity Penaeus vannamei",
        "nitrite shrimp pond aquaculture",
        "hydrogen sulfide shrimp culture",
        "amonia nitrito camarao cultivo",
    ],
    "systems": [
        "biofloc technology shrimp BFT",
        "recirculating aquaculture system shrimp RAS",
        "probiotics shrimp pond water",
        "bioflocos camarao",
        "aeration shrimp pond dissolved oxygen",
    ],
    "diseases": [
        "WSSV white spot shrimp water quality",
        "AHPND EMS Vibrio parahaemolyticus shrimp",
        "EHP Enterocytozoon hepatopenaei shrimp",
        "Vibrio shrimp aquaculture",
    ],
}


def safe_get(url, params=None, timeout=20, retries=2):
    for i in range(retries + 1):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
            if r.status_code == 200:
                return r
            print(f"  [HTTP {r.status_code}] {url[:80]}")
        except Exception as e:
            print(f"  [ERR {type(e).__name__}] {url[:80]}")
        time.sleep(1 + i * 2)
    return None


# ============================================================
# Source 1: Europe PMC (full-text search, open access)
# ============================================================
def europepmc_search(query, page_size=25):
    """Search Europe PMC - returns JSON with full metadata, abstracts, and OA full-text URLs."""
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    params = {
        "query": query + " AND (OPEN_ACCESS:Y)",
        "format": "json",
        "pageSize": page_size,
        "resultType": "core",
    }
    r = safe_get(url, params=params)
    if not r:
        return []
    try:
        data = r.json()
        return data.get("resultList", {}).get("result", [])
    except Exception:
        return []


def europepmc_fulltext(pmcid):
    """Fetch full-text XML from Europe PMC."""
    if not pmcid:
        return ""
    pmcid = pmcid.replace("PMC", "")
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/PMC{pmcid}/fullTextXML"
    r = safe_get(url)
    if not r:
        return ""
    try:
        soup = BeautifulSoup(r.text, "lxml-xml")
        # Strip refs/tables markup, keep narrative text
        for tag in soup.find_all(["ref-list", "table-wrap", "fig"]):
            tag.decompose()
        body = soup.find("body")
        if body:
            return body.get_text(" ", strip=True)
        return soup.get_text(" ", strip=True)[:50000]
    except Exception as e:
        print(f"  [parse err] PMC{pmcid}: {e}")
        return ""


# ============================================================
# Source 2: Crossref (metadata for all DOIs incl. SciELO/MDPI/Elsevier)
# ============================================================
def crossref_search(query, rows=20):
    url = "https://api.crossref.org/works"
    params = {
        "query": query,
        "rows": rows,
        "filter": "type:journal-article",
        "select": "DOI,title,abstract,author,published-print,published-online,container-title,publisher,URL,license",
    }
    r = safe_get(url, params=params)
    if not r:
        return []
    try:
        return r.json().get("message", {}).get("items", [])
    except Exception:
        return []


# ============================================================
# Source 3: DOAJ (open access journals)
# ============================================================
def doaj_search(query, page_size=20):
    url = f"https://doaj.org/api/search/articles/{urllib.parse.quote(query)}"
    params = {"pageSize": page_size}
    r = safe_get(url, params=params)
    if not r:
        return []
    try:
        return r.json().get("results", [])
    except Exception:
        return []


# ============================================================
# Source 4: NCBI PubMed E-utilities
# ============================================================
def pubmed_search(query, retmax=20):
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {"db": "pubmed", "term": query, "retmax": retmax, "retmode": "json"}
    r = safe_get(url, params=params)
    if not r:
        return []
    try:
        return r.json().get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []


def pubmed_fetch(pmids):
    if not pmids:
        return ""
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    params = {"db": "pubmed", "id": ",".join(pmids), "rettype": "abstract", "retmode": "xml"}
    r = safe_get(url, params=params)
    return r.text if r else ""


def parse_pubmed_xml(xml_text):
    if not xml_text:
        return []
    soup = BeautifulSoup(xml_text, "lxml-xml")
    out = []
    for art in soup.find_all("PubmedArticle"):
        title_t = art.find("ArticleTitle")
        abst_t = art.find_all("AbstractText")
        journal = art.find("Title")
        year = art.find("PubDate")
        authors = []
        for a in art.find_all("Author")[:6]:
            last = a.find("LastName")
            init = a.find("Initials")
            if last:
                authors.append(f"{last.text} {init.text if init else ''}".strip())
        pmid = art.find("PMID")
        out.append({
            "source": "PubMed",
            "pmid": pmid.text if pmid else "",
            "title": title_t.text if title_t else "",
            "abstract": " ".join(a.text for a in abst_t if a.text),
            "journal": journal.text if journal else "",
            "year": year.get_text(" ", strip=True) if year else "",
            "authors": authors,
        })
    return out


# ============================================================
# Source 5: FAO publications (HTML scrape)
# ============================================================
def fao_search(query):
    url = "https://www.fao.org/search/en/"
    params = {"q": query, "f": "doctype:Publication"}
    r = safe_get(url, params=params)
    if not r:
        return []
    soup = BeautifulSoup(r.text, "lxml")
    out = []
    for a in soup.select("a")[:50]:
        href = a.get("href", "")
        text = a.get_text(strip=True)
        if href and len(text) > 20 and ("publication" in href.lower() or "doc" in href.lower()):
            out.append({"source": "FAO", "title": text, "url": href})
    return out[:10]


# ============================================================
# Source 6: Embrapa (BR aquaculture publications)
# ============================================================
def embrapa_search(query):
    url = "https://www.embrapa.br/busca-de-publicacoes/-/publicacao/buscaSimples"
    params = {"_buscapublicacao_WAR_pcebusca6_1portlet_keyword": query}
    r = safe_get(url, params=params)
    if not r:
        return []
    soup = BeautifulSoup(r.text, "lxml")
    out = []
    for item in soup.select(".item-list, .resultado-busca, article")[:20]:
        title_el = item.find(["h3", "h4", "a"])
        if title_el:
            txt = title_el.get_text(strip=True)
            if len(txt) > 20:
                out.append({"source": "Embrapa", "title": txt})
    return out


# ============================================================
# Main orchestration
# ============================================================
def run_scrape():
    all_results = {topic: [] for topic in QUERIES}

    for topic, queries in QUERIES.items():
        print(f"\n=== TOPIC: {topic} ===")
        for q in queries:
            print(f"\n-- Query: {q}")

            # Europe PMC (best source - full-text OA)
            print("  Europe PMC...")
            epmc = europepmc_search(q, page_size=15)
            for item in epmc:
                pmcid = item.get("pmcid", "")
                rec = {
                    "source": "EuropePMC",
                    "title": item.get("title", ""),
                    "abstract": item.get("abstractText", ""),
                    "authors": [a.strip() for a in item.get("authorString", "").split(",")][:6],
                    "journal": item.get("journalTitle", ""),
                    "year": item.get("pubYear", ""),
                    "doi": item.get("doi", ""),
                    "pmcid": pmcid,
                    "pmid": item.get("pmid", ""),
                    "is_oa": item.get("isOpenAccess", "N") == "Y",
                    "query": q,
                    "topic": topic,
                }
                if pmcid and rec["is_oa"]:
                    rec["fulltext"] = europepmc_fulltext(pmcid)[:30000]
                all_results[topic].append(rec)
            print(f"    -> {len(epmc)} Europe PMC results")
            time.sleep(0.5)

            # PubMed for additional abstracts
            print("  PubMed...")
            pmids = pubmed_search(q, retmax=15)
            if pmids:
                xml = pubmed_fetch(pmids)
                parsed = parse_pubmed_xml(xml)
                for p in parsed:
                    p["query"] = q
                    p["topic"] = topic
                all_results[topic].extend(parsed)
                print(f"    -> {len(parsed)} PubMed results")
            time.sleep(0.5)

            # Crossref for metadata coverage (SciELO/MDPI/Elsevier indexed here)
            print("  Crossref...")
            cr = crossref_search(q, rows=10)
            for item in cr:
                rec = {
                    "source": "Crossref",
                    "title": (item.get("title") or [""])[0],
                    "abstract": re.sub(r"<[^>]+>", " ", item.get("abstract", "") or ""),
                    "authors": [f"{a.get('given','')} {a.get('family','')}".strip()
                                for a in item.get("author", [])][:6],
                    "journal": (item.get("container-title") or [""])[0],
                    "publisher": item.get("publisher", ""),
                    "doi": item.get("DOI", ""),
                    "url": item.get("URL", ""),
                    "year": (item.get("published-print") or item.get("published-online") or {})
                            .get("date-parts", [[None]])[0][0],
                    "query": q,
                    "topic": topic,
                }
                all_results[topic].append(rec)
            print(f"    -> {len(cr)} Crossref results")
            time.sleep(0.5)

            # DOAJ
            print("  DOAJ...")
            dj = doaj_search(q, page_size=10)
            for item in dj:
                bib = item.get("bibjson", {})
                rec = {
                    "source": "DOAJ",
                    "title": bib.get("title", ""),
                    "abstract": bib.get("abstract", ""),
                    "authors": [a.get("name", "") for a in bib.get("author", [])][:6],
                    "journal": bib.get("journal", {}).get("title", ""),
                    "year": bib.get("year", ""),
                    "query": q,
                    "topic": topic,
                }
                all_results[topic].append(rec)
            print(f"    -> {len(dj)} DOAJ results")
            time.sleep(0.5)

        # Embrapa (PT only - shrimp culture related)
        if topic in ("physicochemical", "systems"):
            print("  Embrapa (PT)...")
            emb = embrapa_search("camarao qualidade agua")
            for e in emb:
                e["topic"] = topic
            all_results[topic].extend(emb)

    # Dedupe by title+doi
    deduped = {}
    for topic, items in all_results.items():
        seen = set()
        kept = []
        for it in items:
            key = (it.get("doi", "").lower() or it.get("title", "")[:80].lower())
            if key and key not in seen:
                seen.add(key)
                kept.append(it)
        deduped[topic] = kept
        print(f"\n[{topic}] {len(items)} -> {len(kept)} after dedupe")

    out_file = OUT / "scraped_data.json"
    out_file.write_text(json.dumps(deduped, ensure_ascii=False, indent=2))
    print(f"\n✓ Saved to {out_file}")
    return deduped


if __name__ == "__main__":
    run_scrape()
