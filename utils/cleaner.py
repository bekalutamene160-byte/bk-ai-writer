def clean_final(text: str) -> str:
    """
    Final cleanup layer for perfect readability and formatting.
    """

    if not text:
        return "AI failed to generate final content."

    # remove unwanted symbols
    text = text.replace("*", "")

    lines = [line.strip() for line in text.split("\n")]

    cleaned_lines = []
    for line in lines:
        if not line:
            continue

        # fix broken commas at beginning
        if line.startswith(","):
            line = line.lstrip(", ").strip()

        # fix repeated spaces
        line = " ".join(line.split())

        cleaned_lines.append(line)

    # enforce LinkedIn-style spacing
    final_text = "\n\n".join(cleaned_lines)

    return final_text.strip()


def humanize_tone(text: str) -> str:
    """
    Remove robotic / AI-like phrases.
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

        # remove weak phrasing
        if any(phrase in line.lower() for phrase in weak_phrases):
            continue

        improved_lines.append(line)

    # allow depth
    if len(improved_lines) > 25:
        improved_lines = improved_lines[:25]

    return "\n".join(improved_lines)