from agents.planner import create_plan
from agents.retriever import retrieve_papers
from agents.summarizer import summarize
from agents.output import save_results

topic = input("Enter a research topic: ")

plan = create_plan(topic)

all_papers = []

for query in plan["queries"]:
    papers = retrieve_papers(query)
    all_papers.extend(papers)

# Remove duplicate papers using DOI
unique_papers = {}

for paper in all_papers:
    key = paper.get("doi") or paper.get("title")
    unique_papers[key] = paper

papers = list(unique_papers.values())

report = summarize(papers)

save_results(report, papers)

print("\nResearch Summary\n")
print(report)
print("\nFiles saved successfully.")