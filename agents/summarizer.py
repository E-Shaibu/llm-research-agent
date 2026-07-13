def summarize(papers):
    """
    Generates a Markdown report from retrieved papers.

    Args:
        papers (list): Academic papers retrieved by the Retriever Agent.

    Returns:
        str: Formatted research summary.
    """

    if not papers:
        return "No papers were found."

    report = "# Research Literature Summary\n\n"

    report += f"Number of papers retrieved: {len(papers)}\n\n"

    report += "## Key Research Papers\n\n"

    for index, paper in enumerate(papers, start=1):

        report += f"### {index}. {paper.get('title')}\n"

        report += f"- Publication Year: {paper.get('year')}\n"

        if paper.get("source"):
            report += f"- Source: {paper.get('source')}\n"

        if paper.get("doi"):
            report += f"- DOI: {paper.get('doi')}\n"

        report += "\n"

    report += (
        "## Summary\n\n"
        "The research agent retrieved academic literature "
        "related to the selected topic. The retrieved papers "
        "provide evidence from existing scholarly sources "
        "and can support further analysis of the research area."
    )

    return report