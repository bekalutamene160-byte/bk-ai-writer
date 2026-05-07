from agents.hook import generate_hook
from agents.researcher import research
from agents.writer import write_article
from agents.editor import edit_article


def run_pipeline(topic: str) -> str:
    """
    Core AI Engine (SaaS-safe version)
    Returns final LinkedIn post only
    """

    hook = generate_hook(topic)
    if not hook:
        return "Hook error"

    research_data = research(topic)
    if not research_data:
        return "Research error"

    draft = write_article(topic, hook, research_data)
    if not draft:
        return "Writer error"

    final_post = edit_article(draft, topic, hook)
    if not final_post:
        return "Editor error"

    return final_post