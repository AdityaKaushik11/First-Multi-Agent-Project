import streamlit as st
from pipeline import run_research_pipeline

st.set_page_config(
    page_title="ResearchMind — Multi-Agent AI System",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------------
# Session state
# ----------------------------------------------------------------------------
if "state" not in st.session_state:
    st.session_state.state = None
if "topic_input" not in st.session_state:
    st.session_state.topic_input = ""
if "pipeline_status" not in st.session_state:
    # idle -> running -> done -> error
    st.session_state.pipeline_status = ["idle", "idle", "idle", "idle"]
if "is_running" not in st.session_state:
    st.session_state.is_running = False

EXAMPLE_TOPICS = ["LLM agents 2025", "CRISPR gene editing", "Fusion energy progress"]

AGENTS = [
    ("01", "Search Agent", "Gathers recent web information"),
    ("02", "Reader Agent", "Scrapes & extracts deep content"),
    ("03", "Writer Chain", "Drafts the full research report"),
    ("04", "Critic Chain", "Reviews & scores the report"),
]

STATUS_LABEL = {"idle": "WAITING", "running": "RUNNING", "done": "DONE", "error": "ERROR"}


def set_topic(value: str):
    st.session_state.topic_input = value


# ----------------------------------------------------------------------------
# Styling
# ----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .stApp {
        background: radial-gradient(ellipse 80% 50% at 50% -10%, rgba(247,147,30,0.09), transparent),
                    #08080a;
        color: #f2f0ec;
    }

    #MainMenu, header, footer { visibility: hidden; }
    .block-container { padding-top: 2.5rem; padding-bottom: 3rem; max-width: 1200px; }

    /* ---------- Hero ---------- */
    .eyebrow {
        text-align: center;
        letter-spacing: 0.32em;
        font-size: 0.72rem;
        font-weight: 600;
        color: #f7931e;
        font-family: 'JetBrains Mono', monospace;
        margin-bottom: 0.9rem;
    }
    .hero-title {
        text-align: center;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 4.6rem;
        line-height: 1.02;
        letter-spacing: -0.02em;
        margin-bottom: 1.1rem;
    }
    .hero-title .mind {
        background: linear-gradient(100deg, #ffb45c 0%, #f7931e 45%, #ff5f2e 100%);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }
    .hero-sub {
        text-align: center;
        color: #9b9aa3;
        font-size: 1.08rem;
        max-width: 640px;
        margin: 0 auto 2.4rem auto;
        line-height: 1.6;
    }
    hr.divider { border: none; border-top: 1px solid rgba(255,255,255,0.08); margin: 0 0 2.4rem 0; }

    /* ---------- Section labels ---------- */
    .section-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        letter-spacing: 0.22em;
        color: #f7931e;
        font-weight: 600;
        margin-bottom: 0.6rem;
    }
    .pipeline-heading {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 1.5rem;
        margin-bottom: 1rem;
    }

    /* ---------- Text input ---------- */
    div[data-testid="stTextInput"] input {
        background: #131318 !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        border-radius: 10px !important;
        color: #f2f0ec !important;
        padding: 0.85rem 1rem !important;
        font-size: 0.98rem !important;
    }
    div[data-testid="stTextInput"] input:focus {
        border-color: #f7931e !important;
        box-shadow: 0 0 0 1px #f7931e !important;
    }
    div[data-testid="stTextInput"] input::placeholder { color: #5f5e68 !important; }

    /* ---------- Run button (primary) ---------- */
    div[data-testid="stFormSubmitButton"] button {
        background: linear-gradient(100deg, #ffb45c 0%, #f7931e 50%, #ff5f2e 100%) !important;
        color: #16110a !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        padding: 0.8rem 0 !important;
        width: 100% !important;
        box-shadow: 0 8px 24px rgba(247,147,30,0.28) !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }
    div[data-testid="stFormSubmitButton"] button:hover {
        transform: translateY(-1px);
        box-shadow: 0 10px 30px rgba(247,147,30,0.4) !important;
    }
    div[data-testid="stFormSubmitButton"] button p { color: #16110a !important; font-weight: 600 !important; }

    /* ---------- Example topic chips ---------- */
    .chip-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        letter-spacing: 0.18em;
        color: #6b6a73;
        margin: 1.4rem 0 0.6rem 0;
    }
    div[data-testid="column"] div[data-testid="stButton"] button {
        background: #131318 !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        border-radius: 8px !important;
        color: #c8c7cf !important;
        font-size: 0.85rem !important;
        padding: 0.4rem 0.9rem !important;
        font-weight: 400 !important;
    }
    div[data-testid="column"] div[data-testid="stButton"] button:hover {
        border-color: #f7931e !important;
        color: #f7931e !important;
    }

    /* ---------- Pipeline cards ---------- */
    .pcard {
        background: #131318;
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 12px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 0.9rem;
        transition: border-color 0.2s ease;
    }
    .pcard.running { border-color: rgba(247,147,30,0.55); box-shadow: 0 0 0 1px rgba(247,147,30,0.15); }
    .pcard.done { border-color: rgba(90,200,140,0.4); }
    .pcard-top { display: flex; justify-content: space-between; align-items: baseline; }
    .pcard-title { font-family: 'Space Grotesk', sans-serif; font-weight: 600; font-size: 1.02rem; }
    .pcard-num { color: #f7931e; font-family: 'JetBrains Mono', monospace; font-size: 0.78rem; margin-right: 0.5rem; }
    .pcard-desc { color: #7e7d87; font-size: 0.85rem; margin-top: 0.25rem; }
    .pill {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.65rem;
        letter-spacing: 0.12em;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
        font-weight: 500;
    }
    .pill.idle { color: #6b6a73; background: rgba(255,255,255,0.04); }
    .pill.running { color: #f7931e; background: rgba(247,147,30,0.12); }
    .pill.done { color: #5ac88c; background: rgba(90,200,140,0.12); }
    .pill.error { color: #ff6b6b; background: rgba(255,107,107,0.12); }

    /* ---------- Footer ---------- */
    .footer {
        text-align: center;
        color: #4c4b54;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        letter-spacing: 0.08em;
        margin-top: 3rem;
    }

    /* Tabs for results */
    button[data-baseweb="tab"] { font-family: 'Inter', sans-serif; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# Hero
# ----------------------------------------------------------------------------
st.markdown('<div class="eyebrow">MULTI-AGENT AI SYSTEM</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-title">Research<span class="mind">Mind</span></div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="hero-sub">Four specialized AI agents collaborate — searching, scraping, writing, '
    'and critiquing — to deliver a polished research report on any topic.</div>',
    unsafe_allow_html=True,
)
st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# Main layout: input (left) + pipeline status (right)
# ----------------------------------------------------------------------------
left, right = st.columns([1.3, 1], gap="large")

with left:
    st.markdown('<div class="section-label">RESEARCH TOPIC</div>', unsafe_allow_html=True)

    with st.form("research_form", clear_on_submit=False):
        topic = st.text_input(
            "Research topic",
            value=st.session_state.topic_input,
            placeholder="e.g. Quantum computing breakthroughs in 2025",
            label_visibility="collapsed",
        )
        submitted = st.form_submit_button("⚡ Run Research Pipeline")

    st.markdown('<div class="chip-label">TRY →</div>', unsafe_allow_html=True)
    chip_cols = st.columns(len(EXAMPLE_TOPICS))
    for col, ex in zip(chip_cols, EXAMPLE_TOPICS):
        with col:
            if st.button(ex, key=f"chip_{ex}", use_container_width=True):
                set_topic(ex)
                st.rerun()

with right:
    st.markdown('<div class="pipeline-heading">Pipeline</div>', unsafe_allow_html=True)
    pipeline_placeholder = st.container()


def render_pipeline(container, statuses):
    with container:
        st.empty()
        html = ""
        for (num, name, desc), status in zip(AGENTS, statuses):
            html += f"""
            <div class="pcard {status}">
                <div class="pcard-top">
                    <div class="pcard-title"><span class="pcard-num">{num}</span>{name}</div>
                    <span class="pill {status}">{STATUS_LABEL[status]}</span>
                </div>
                <div class="pcard-desc">{desc}</div>
            </div>
            """
        st.markdown(html, unsafe_allow_html=True)


render_pipeline(pipeline_placeholder, st.session_state.pipeline_status)

# ----------------------------------------------------------------------------
# Run pipeline
# ----------------------------------------------------------------------------
if submitted:
    if not topic.strip():
        st.warning("Please enter a topic before running the pipeline.")
    else:
        st.session_state.topic_input = topic
        st.session_state.pipeline_status = ["running", "running", "running", "running"]
        render_pipeline(pipeline_placeholder, st.session_state.pipeline_status)

        with st.spinner("Agents are working — this can take a minute..."):
            try:
                result_state = run_research_pipeline(topic)
                st.session_state.state = result_state
                st.session_state.pipeline_status = ["done", "done", "done", "done"]
            except Exception as e:
                st.session_state.pipeline_status = ["error", "error", "error", "error"]
                st.session_state.state = None
                st.error(f"Pipeline failed: {e}")

        render_pipeline(pipeline_placeholder, st.session_state.pipeline_status)

# ----------------------------------------------------------------------------
# Results
# ----------------------------------------------------------------------------
state = st.session_state.state
if state:
    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown(f'<div class="section-label">RESULTS — {st.session_state.topic_input.upper()}</div>', unsafe_allow_html=True)

    tab_report, tab_feedback, tab_search, tab_scraped = st.tabs(
        ["📄 Report", "🧐 Critic Feedback", "🔍 Search Results", "📰 Scraped Content"]
    )

    with tab_report:
        st.markdown(state.get("report", "_No report generated._"))
        st.download_button(
            "Download report as .md",
            data=str(state.get("report", "")),
            file_name=f"{st.session_state.topic_input.replace(' ', '_')}_report.md",
            mime="text/markdown",
        )

    with tab_feedback:
        st.markdown(state.get("feedback", "_No feedback generated._"))

    with tab_search:
        st.text_area("Raw search results", value=str(state.get("search_results", "")), height=300, label_visibility="collapsed")

    with tab_scraped:
        st.text_area("Raw scraped content", value=str(state.get("scraped_content", "")), height=300, label_visibility="collapsed")

st.markdown(
    '<div class="footer">RESEARCHMIND · POWERED BY LANGCHAIN MULTI-AGENT PIPELINE · BUILT WITH STREAMLIT</div>',
    unsafe_allow_html=True,
)