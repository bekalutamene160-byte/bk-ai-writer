from utils.llm import call_llm


def select_best_hook(hooks: list[str]) -> str:
    """
    Selects most viral hook based on psychological impact.
    """

    prompt = f"""
You are an expert viral content strategist.

Choose the SINGLE BEST HOOK from the list below.

Rules:
- Pick the hook with highest emotional impact
- Prefer curiosity or controversy
- Prefer short + punchy hooks
- Return ONLY the hook text

HOOKS:
{chr(10).join(hooks)}
"""

    response = call_llm(prompt)

    if not response:
        return hooks[0] if hooks else ""

    return response.strip()