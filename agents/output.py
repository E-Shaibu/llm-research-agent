"""
Output Agent

Stores generated reports and metadata for later inspection.
"""
import json


def save_results(report, papers):

    # Save Markdown report
    with open("outputs/report.md", "w") as file:
        file.write(report)

    # Save structured JSON output
    with open("outputs/results.json", "w") as file:
        json.dump(papers, file, indent=4)