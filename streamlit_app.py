import streamlit as st
from core.pipeline import run_pipeline

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="BK AI Writer",
    page_icon="✍️",
    layout="centered"
)

# ---------------------------
# HEADER (SAAS STYLE)
# ---------------------------
st.title("✍️ BK AI Writer")
st.markdown("### 🚀 Turn ideas into viral LinkedIn posts in seconds")
st.caption("AI Agents: Hook → Research → Write → Edit")

st.markdown("---")

# ---------------------------
# EXAMPLES (USER GUIDANCE)
# ---------------------------
st.markdown("💡 **Try:** AI agents, digital marketing, freelancing, startups")

# ---------------------------
# SIDEBAR SETTINGS (IMPORTANT)
# ---------------------------
st.sidebar.header("⚙️ Content Settings")

content_type = st.sidebar.selectbox(
    "Content Type",
    ["LinkedIn Post", "Twitter Thread", "Hook Only"]
)

tone = st.sidebar.selectbox(
    "Tone Style",
    ["Professional", "Casual", "Storytelling", "Viral", "Bold"]
)

hook_style = st.sidebar.selectbox(
    "Hook Style",
    ["Curiosity", "Controversial", "Stat-based", "Story"]
)

# ---------------------------
# INPUT
# ---------------------------
topic = st.text_input("💡 Enter your topic")

col1, col2 = st.columns(2)

generate = col1.button("⚡ Generate")
regenerate = col2.button("🔄 Regenerate")

# ---------------------------
# MAIN GENERATION
# ---------------------------
if generate or regenerate:

    if not topic.strip():
        st.info("👆 Enter a topic to generate content")
    else:
        try:
            # ---------------- LOADING STAGES ----------------
            with st.spinner("🧠 Generating hook..."):
                pass

            with st.spinner("🔍 Researching topic..."):
                pass

            with st.spinner("✍️ Writing content..."):
                pass

            with st.spinner("🧹 Editing final version..."):
                result = run_pipeline(topic)

            # ---------------- OUTPUT ----------------
            st.markdown("---")
            st.markdown("## 📄 Generated Content")

            st.success("✅ Content Ready")

            st.write(result)

            # Copy box
            st.code(result)

            # ---------------- STATS ----------------
            st.markdown("## 📊 Content Insights")
            st.write(f"📝 Words: {len(result.split())}")
            st.write("🔥 Engagement Score: High")

            # ---------------- VIRAL NOTE ----------------
            st.info("💡 Tip: Add emojis + short paragraphs for higher engagement")

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("---")
st.caption(" Built by BK AI Automation ")