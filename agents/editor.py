from utils.llm import call_llm
from utils.prompts import build_editor_prompt
from utils.cleaner import clean_final, humanize_tone, enhance_output


def clean_final(text: str) -> str:
    """
    Final cleanup layer for perfect readability.
    """

    if not text:
        return "AI failed to generate final content."

    # remove weird symbols
    text = text.replace("*", "")

    # normalize + fix broken lines
    lines = [line.strip() for line in text.split("\n")]

    cleaned_lines = []
    for line in lines:
        if not line:
            continue

        # 🔥 FIX: remove broken commas at start
        if line.startswith(","):
            line = line.lstrip(", ").strip()

        cleaned_lines.append(line)

    # enforce spacing (LinkedIn style)
    final_text = "\n\n".join(cleaned_lines)

    return final_text.strip()


def humanize_tone(text: str) -> str:
    """
    Remove common AI phrases and make tone more natural.
    """

    if not text:
        return text

    replacements = {
        "The truth is": "",
        "In conclusion": "",
        "It is important to note that": "",
        "It starts with": "",
        "Additionally": "",
        "Moreover": "",
        "Furthermore": "",
        "Overall": "",
    }

    for phrase, replacement in replacements.items():
        text = text.replace(phrase, replacement)

    return text.strip()


def enhance_output(text: str) -> str:
    """
    Improve clarity and punch WITHOUT destroying structure.
    """

    if not text:
        return text

    weak_phrases = [
        "in many ways",
        "it is important",
        "you should consider",
        "there are many",
        "helps to",
    ]

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    improved_lines = []

    for line in lines:
        # keep meaningful lines
        if len(line) < 20:
            continue

        # lightly filter weak phrasing
        if any(phrase in line.lower() for phrase in weak_phrases):
            continue

        improved_lines.append(line)

    # allow depth
    if len(improved_lines) > 25:
        improved_lines = improved_lines[:25]

    return "\n".join(improved_lines)


def edit_article(draft: str, topic: str, hook: str) -> str:
    """
    Final polishing agent:
    Makes content punchy, clean, and engaging.
    """

    prompt = build_editor_prompt(draft, topic, hook)

    response = call_llm(prompt)

    if not response:
        return "Editor error: empty response"

    # Layer 1: human tone
    humanized = humanize_tone(response)

    # Layer 2: smarter enhancement
    enhanced = enhance_output(humanized)

    # Final formatting
    return clean_final(enhanced)