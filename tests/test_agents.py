from agents.planner import create_plan


def test_planner_creates_queries():

    topic = "Artificial Intelligence"

    plan = create_plan(topic)

    assert plan["topic"] == topic
    assert len(plan["queries"]) > 0


def test_planner_contains_topic():

    topic = "Data Science"

    plan = create_plan(topic)

    for query in plan["queries"]:
        assert topic in query