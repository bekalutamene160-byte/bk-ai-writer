from utils.llm import call_llm
from utils.prompts import build_writer_prompt


def clean_output(text: str) -> str:
    """
    Clean AI output to remove noise and enforce readability.
    """

    if not text:
        return "AI failed to generate content."

    # remove weird symbols
    text = text.replace("*", "")

    # normalize spacing
    lines = [line.strip() for line in text.split("\n")]

    # remove empty duplicates
    cleaned_lines = []
    prev = ""
    for line in lines:
        if line and line != prev:
            cleaned_lines.append(line)
        prev = line

    return "\n".join(cleaned_lines)


def write_article(topic: str, hook: str, research: str) -> str:
    """
    Generate a high-quality LinkedIn post using viral structure.
    """

    prompt = build_writer_prompt(topic, hook, research)

    response = call_llm(prompt)

    return clean_output(response)