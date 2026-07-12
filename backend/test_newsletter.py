from tools.newsletter_tool import generate_newsletter

sample = """
Article 1

Summary:
OpenAI launched new AI Agents.

Article 2

Summary:
Google released Gemini 3.
"""

newsletter = generate_newsletter(sample)

print(newsletter)