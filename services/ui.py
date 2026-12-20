"""Look and feel for CyberSahaara PK: one CSS block plus small HTML helpers.

Called once from app.py on every run, so every page (Home and the four modules) is styled.
Colours also come from .streamlit/config.toml; the CSS only adds what the theme cannot.
"""
from __future__ import annotations

import html

import streamlit as st

_CSS = """
<style>
:root {
  --cs-accent: #2DD4BF;
  --cs-accent-2: #38BDF8;
  --cs-panel: #111B2E;
  --cs-border: rgba(148, 163, 184, 0.18);
  --cs-muted: #93A4BD;
}

/* page width and rhythm */
.block-container { max-width: 1080px; padding-top: 2.4rem; padding-bottom: 6rem; }
footer { visibility: hidden; }

/* hero */
.cs-hero {
  padding: 1.7rem 1.9rem; margin-bottom: 1.2rem; border-radius: 20px;
  border: 1px solid var(--cs-border);
  background: linear-gradient(135deg, rgba(45,212,191,.18), rgba(56,189,248,.10) 55%, rgba(17,27,46,.55));
}
.cs-hero .cs-title { font-size: 2.1rem; font-weight: 700; letter-spacing: -0.02em; line-height: 1.15; }
.cs-hero .cs-sub { margin-top: .45rem; color: var(--cs-muted); font-size: 1.02rem; max-width: 46rem; }
.cs-chips { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1rem; }
.cs-chip {
  display: inline-flex; align-items: center; gap: .45rem; padding: .22rem .75rem;
  border-radius: 999px; font-size: .78rem; color: #D5DEEB;
  border: 1px solid var(--cs-border); background: rgba(255,255,255,.04);
}
.cs-dot { width: .5rem; height: .5rem; border-radius: 50%; background: #34D399; }
.cs-dot.off { background: #F59E0B; }

/* module cards */
.cs-card {
  height: 100%; padding: 1rem 1.1rem; border-radius: 16px;
  border: 1px solid var(--cs-border); background: var(--cs-panel);
  transition: border-color .15s ease, transform .15s ease;
}
.cs-card:hover { border-color: rgba(45,212,191,.55); transform: translateY(-1px); }
.cs-card .cs-ic { font-size: 1.55rem; }
.cs-card .cs-name { margin-top: .35rem; font-weight: 650; font-size: 1.02rem; }
.cs-card .cs-blurb { margin-top: .2rem; color: var(--cs-muted); font-size: .86rem; line-height: 1.4; }
.cs-section { margin: 1.4rem 0 .5rem 0; font-weight: 650; font-size: .95rem; color: var(--cs-muted);
  text-transform: uppercase; letter-spacing: .06em; }

/* chat */
[data-testid="stChatMessage"] { background: transparent; padding: .55rem .15rem; gap: .8rem; }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
  background: rgba(56,189,248,.08); border: 1px solid rgba(56,189,248,.18);
  border-radius: 16px; padding: .7rem 1rem;
}
[data-testid="stChatInput"] { border-radius: 16px; }

/* quick-reply options under a question */
[class*="st-key-opt_"] button {
  border-radius: 999px; padding: .3rem 1rem;
  border: 1px solid rgba(45,212,191,.45); background: rgba(45,212,191,.08);
}
[class*="st-key-opt_"] button:hover { background: rgba(45,212,191,.18); border-color: var(--cs-accent); }

/* example prompts on the welcome view */
[class*="st-key-ex_"] button { text-align: left; justify-content: flex-start; border-radius: 12px; }

/* history panel */
[data-testid="stSidebar"] { background: #0E1626; border-right: 1px solid var(--cs-border); }
.cs-side-title { font-weight: 700; font-size: 1.05rem; margin: .2rem 0 .6rem 0; }
[data-testid="stSidebar"] .stButton > button { border-radius: 10px; }
[data-testid="stSidebar"] [class*="st-key-cs_chat_"] button { justify-content: flex-start; text-align: left; }
[class*="st-key-cs_chat_active_"] button {
  background: rgba(45,212,191,.14); border-color: rgba(45,212,191,.55);
}
[data-testid="stSidebar"] [class*="st-key-cs_del_"] button { border-color: transparent; background: transparent; padding: .25rem; }
[data-testid="stSidebar"] [class*="st-key-cs_del_"] button:hover { background: rgba(251,113,133,.15); }

/* general controls */
.stButton > button, .stTextInput input, .stTextArea textarea { border-radius: 12px; }
[data-testid="stExpander"] { border-radius: 14px; border-color: var(--cs-border); }
[data-testid="stMetric"] {
  background: var(--cs-panel); border: 1px solid var(--cs-border); border-radius: 14px; padding: .8rem 1rem;
}
</style>
"""


def inject_css() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)


def hero(title: str, subtitle: str, chips: list[tuple[str, bool]]) -> None:
    """Gradient banner. `chips` is a list of (label, is_ok); not-ok chips get an amber dot."""
    chip_html = "".join(
        f'<span class="cs-chip"><span class="cs-dot{"" if ok else " off"}"></span>{html.escape(label)}</span>'
        for label, ok in chips
    )
    st.markdown(
        f'<div class="cs-hero"><div class="cs-title">{html.escape(title)}</div>'
        f'<div class="cs-sub">{html.escape(subtitle)}</div>'
        f'<div class="cs-chips">{chip_html}</div></div>',
        unsafe_allow_html=True,
    )


def section_label(text: str) -> None:
    st.markdown(f'<div class="cs-section">{html.escape(text)}</div>', unsafe_allow_html=True)


def module_card(icon: str, name: str, blurb: str) -> None:
    st.markdown(
        f'<div class="cs-card"><div class="cs-ic">{html.escape(icon)}</div>'
        f'<div class="cs-name">{html.escape(name)}</div>'
        f'<div class="cs-blurb">{html.escape(blurb)}</div></div>',
        unsafe_allow_html=True,
    )
