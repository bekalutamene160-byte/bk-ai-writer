from utils.llm import call_llm
from utils.prompts import build_research_prompt


def research(topic: str) -> str:
    """
    Research Agent:
    Generates structured high-signal research for writer agent.
    """

    prompt = build_research_prompt(topic)

    response = call_llm(prompt)

    if not response:
        return "Research error: empty response"

    return response.strip()