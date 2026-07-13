def create_plan(topic):
    return {
        "topic": topic,
        "queries": [
            f"{topic} overview",
            f"benefits of {topic}",
            f"challenges of {topic}",
            f"recent research on {topic}"
        ]
    }