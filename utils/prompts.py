# ===============================
# BK AI WRITER - PROMPT ENGINE
# ===============================

def build_hook_prompt(topic: str) -> str:
    return f"""
You are a viral content expert.

Generate 8 HIGH-IMPACT LinkedIn hooks for the topic below.

Rules:
- Must be short and punchy
- Must trigger curiosity or emotion
- No explanations
- No hashtags
- Avoid generic marketing tone
- Make them scroll-stopping

Topic: {topic}

Return only a Python list of strings.
"""


def build_research_prompt(topic: str) -> str:
    return f"""
You are a research assistant for a LinkedIn content writer.

Task:
Provide 5 key insights, statistics, or real-world ideas about:

Topic: {topic}

Rules:
- Use simple language
- Include data if possible
- Focus on business relevance
- No fluff
- No storytelling

Format:
Bullet points only
"""


def build_writer_prompt(topic: str, hook: str, research: str) -> str:
    return f"""
You are a world-class LinkedIn content writer.

Write a HIGH-ENGAGEMENT LinkedIn post using:

Topic: {topic}
Hook: {hook}
Research: {research}

Rules:
- Start with the hook
- Use storytelling style
- Add short paragraphs
- Use simple but powerful language
- Include emotional and practical insight
- Add 3–5 key insights from research naturally inside content
- End with a strong question or CTA
- Make it feel human, not AI-written

Structure:
Hook
Story/Context
Insights
Conclusion + CTA

NO hashtags in body.
"""


def build_editor_prompt(topic: str, hook: str, draft: str) -> str:
    return f"""
You are a professional content editor.

Improve this LinkedIn post:

Topic: {topic}
Hook: {hook}
Draft: {draft}

Editing rules:
- Improve clarity and flow
- Remove repetition
- Make sentences punchy
- Improve emotional impact
- Ensure smooth storytelling
- Keep structure intact
- Make it more viral and engaging

Return ONLY final polished post.
"""


def get_system_message() -> str:
    return """
You are BK AI Writer Engine.
Your job is to generate viral LinkedIn content with:
Hook → Research → Writing → Editing pipeline.

Always prioritize:
- clarity
- engagement
- storytelling
- simplicity
"""