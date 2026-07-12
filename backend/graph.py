from typing import TypedDict

from tools.search_tool import search_ai_news
from tools.summarize_tool import summarize_article
from tools.newsletter_tool import generate_newsletter
from tools.review_tool import review_newsletter
from tools.email_tool import save_newsletter

from langgraph.graph import StateGraph, END


class AgentState(TypedDict):
    goal: str
    articles: list
    summaries: str
    newsletter: str
    reviewed_newsletter: str


# ---------------- Planner ---------------- #

def planner(state):
    print("\n========== PLANNER ==========")
    print("Goal:", state["goal"])
    return state


# ---------------- Search ---------------- #

def search_node(state):
    print("\n========== SEARCH ==========")

    articles = search_ai_news("Latest AI Agent News")

    state["articles"] = articles
    return state


# ---------------- Summarize ---------------- #

def summarize_node(state):
    print("\n========== SUMMARIZE ==========")

    all_articles = ""

    for i, article in enumerate(state["articles"], start=1):
        all_articles += f"""
Article {i}

Title:
{article['title']}

Content:
{article['content']}

"""

    summary = summarize_article(all_articles)

    state["summaries"] = summary

    return state


# ---------------- Newsletter ---------------- #

def newsletter_node(state):
    print("\n========== NEWSLETTER ==========")

    newsletter = generate_newsletter(
        state["summaries"]
    )

    state["newsletter"] = newsletter

    return state


# ---------------- Review ---------------- #

def review_node(state):
    print("\n========== REVIEW ==========")

    reviewed = review_newsletter(
        state["newsletter"]
    )

    state["reviewed_newsletter"] = reviewed

    return state


# ---------------- Output ---------------- #

def output_node(state):
    print("\n========== OUTPUT ==========")

    save_newsletter(
        state["reviewed_newsletter"]
    )

    return state


# ---------------- LangGraph ---------------- #

workflow = StateGraph(AgentState)

workflow.add_node("planner", planner)
workflow.add_node("search", search_node)
workflow.add_node("summarize", summarize_node)
workflow.add_node("newsletter", newsletter_node)
workflow.add_node("review", review_node)
workflow.add_node("output", output_node)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "search")
workflow.add_edge("search", "summarize")
workflow.add_edge("summarize", "newsletter")
workflow.add_edge("newsletter", "review")
workflow.add_edge("review", "output")
workflow.add_edge("output", END)

newsletter_graph = workflow.compile()