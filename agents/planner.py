"""
Planner Agent

This agent receives the user's research topic and decomposes it
into multiple targeted search queries that guide the retrieval process.

Author: Emily Shaibu
"""

def create_plan(topic):
    """
    Create a structured research plan from the user's topic.

    Args:
        topic (str): Research topic entered by the user.

    Returns:
        dict: Topic and generated search queries.
    """   
    return {
        "topic": topic,
        "queries": [
            f"{topic} overview",
            f"benefits of {topic}",
            f"challenges of {topic}",
            f"recent research on {topic}"
        ]
    }