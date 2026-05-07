from utils.llm import call_llm
from utils.prompts import build_hook_prompt
import re


def extract_hooks(text: str):
    """
    Extract multiple hooks from LLM output.
    """
    if not text:
        return []

    text = text.replace("*", "")
    text = text.replace('"', "").replace("'", "")

    lines = [l.strip() for l in text.split("\n") if l.strip()]

    hooks = []
    for line in lines:
        # remove numbering
        line = re.sub(r"^\d+\.\s*", "", line)

        if len(line) > 10:
            hooks.append(line)

    return hooks


def score_hook(hook: str) -> int:
    """
    Score hook based on viral psychology signals.
    """

    score = 0
    hook_lower = hook.lower()

    # curiosity triggers
    if "?" in hook:
        score += 2

    # strong words
    power_words = [
        "secret", "truth", "mistake", "wrong", "fail",
        "nobody", "hidden", "shocking", "brutal", "avoid"
    ]

    for word in power_words:
        if word in hook_lower:
            score += 2

    # numbers (very strong)
    if re.search(r"\d", hook):
        score += 2

    # length optimization (ideal 6–12 words)
    word_count = len(hook.split())
    if 6 <= word_count <= 12:
        score += 2

    return score


def select_best_hook(hooks):
    """
    Pick highest scoring hook.
    """
    if not hooks:
        return "AI could not generate hook"

    scored = [(hook, score_hook(hook)) for hook in hooks]

    # sort by score descending
    scored.sort(key=lambda x: x[1], reverse=True)

    return scored[0][0]


def generate_hook(topic: str) -> str:
    """
    Generate and select BEST hook.
    """

    prompt = build_hook_prompt(topic)
    response = call_llm(prompt)

    hooks = extract_hooks(response)

    best_hook = select_best_hook(hooks)

    # final safety trim
    if len(best_hook) > 120:
        best_hook = best_hook[:117] + "..."

    return best_hook