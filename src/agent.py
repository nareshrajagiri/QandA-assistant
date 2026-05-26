from strands import Agent
from strands.models.ollama import OllamaModel

from tools import (
    explain_topic,
    generate_interview_questions
)

from prompts import SYSTEM_PROMPT

# Local LLM model
model = OllamaModel(
    model_id="llama3.1",
    host="http://localhost:11434"
)

# Strands Agent
agent = Agent(
    model=model,
    tools=[
        explain_topic,
        generate_interview_questions
    ],
    system_prompt=SYSTEM_PROMPT
)