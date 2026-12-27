import requests
import xml.etree.ElementTree as ET

def search_arxiv(query, max_results=8):
    """
    Search arXiv for research papers.
    """
    url = "http://export.arxiv.org/api/query"
    params = {
        "search_query": f"all:{query}",
        "start": 0,
        "max_results": max_results,
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
    except Exception as e:
        print(f"arXiv search error: {e}")
        return []

    papers = []

    try:
        root = ET.fromstring(response.content)
        ns = {"atom": "http://www.w3.org/2005/Atom"}

        for entry in root.findall("atom:entry", ns):
            title = entry.findtext("atom:title", default="", namespaces=ns).strip()
            summary = entry.findtext("atom:summary", default="", namespaces=ns).strip()
            published = entry.findtext("atom:published", default="", namespaces=ns).strip()
            year = published[:4] if published else "N/A"

            authors = []
            for author in entry.findall("atom:author", ns):
                name = author.findtext("atom:name", default="", namespaces=ns)
                if name:
                    authors.append(name)

            url = ""
            for link in entry.findall("atom:link", ns):
                if link.attrib.get("rel") == "alternate":
                    url = link.attrib.get("href", "")
                    break

            papers.append({
                "title": title,
                "authors": ", ".join(authors) if authors else "Unknown",
                "summary": summary,
                "url": url,
                "year": year,
            })
    except Exception as e:
        print(f"arXiv parse error: {e}")

    return papers


def search_semantic_scholar(query, limit=8):
    """
    Search Semantic Scholar for research papers.
    """
    url = "https://api.semanticscholar.org/graph/v1/paper/search"
    params = {
        "query": query,
        "limit": limit,
        "fields": "title,authors,year,abstract,url",
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print(f"Semantic Scholar error: {e}")
        return []

    papers = []
    for item in data.get("data", []):
        authors = [a.get("name", "") for a in item.get("authors", [])]
        papers.append({
            "title": item.get("title", "Untitled"),
            "authors": ", ".join(authors) if authors else "Unknown",
            "summary": item.get("abstract", "No summary available.") or "No summary available.",
            "url": item.get("url", ""),
            "year": str(item.get("year", "N/A")),
        })

    return papers


def research_topic(gemini_client, topic):
    """
    Generate a structured research report using Gemini.
    """
    prompt = f"""
    You are an expert research assistant. Provide a comprehensive, structured research report on the following topic:

    Topic: {topic}

    Include:
    1. Overview
    2. Key Concepts
    3. Recent Developments
    4. Applications
    5. Future Directions

    Format your response using clear headings and bullet points.
    """

    try:
        response = gemini_client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return f"⚠️ Research generation error: {e}"
