import json


def save_results(report, papers):

    with open("outputs/report.md", "w") as file:
        file.write(report)

    with open("outputs/results.json", "w") as file:
        json.dump(papers, file, indent=4)