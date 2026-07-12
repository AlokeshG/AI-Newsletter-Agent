from graph import newsletter_graph

initial_state = {
    "goal": "Create a weekly newsletter on latest AI agent news.",
    "articles": [],
    "summaries": [],
    "newsletter": "",
    "reviewed_newsletter": "",
}

result = newsletter_graph.invoke(initial_state)

print("\nAgent completed successfully!")