from strands import tool


@tool
def explain_topic(topic: str) -> str:
    """Explains a given technical topic."""
    return "{topic} is an important concept in computer science and AI systems."


@tool
def generate_interview_questions(skill: str) -> str:
    """
    Generates interview questions for a skill.
    """
    return f"""
Top interview questions for {skill}:

1. Explain the basics of {skill}
2. What are the real-world use cases of {skill}?
3. What are common challenges in {skill}?
4. Explain architecture/design related to {skill}
5. How do you debug problems related to {skill}?
"""