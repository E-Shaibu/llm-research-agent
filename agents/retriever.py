import requests


def retrieve_papers(query):
    url = "https://api.openalex.org/works"

    params = {
        "search": query,
        "per-page": 5
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return []

    data = response.json()

    papers = []

    for paper in data.get("results", []):
        papers.append({
            "title": paper.get("title"),
            "year": paper.get("publication_year"),
            "doi": paper.get("doi")
        })

    return papers