import streamlit as st

from services.chat_service import queue_prompt, render_chat_history, render_main_chat
from services.supabase_client import is_supabase_configured
from services.ui import hero, module_card, section_label

MODULES = [
    ("🚨", "FraudShield", "Check scam SMS, WhatsApp messages and call scripts.", "pages/1_FraudShield.py"),
    ("🌐", "WebShield", "Inspect suspicious links, domains and phone numbers.", "pages/2_WebShield.py"),
    ("🔎", "ThreatShield", "Cyber law, reporting steps and advisories.", "pages/3_ThreatShield.py"),
    ("🤝", "Survivor Shield", "Support contacts and an evidence checklist.", "pages/4_Survivor_Shield.py"),
]

EXAMPLES = [
    "I got an SMS asking for my OTP to claim a BISP prize",
    "Can you check this link: http://bit.ly/fake-bisp-2026",
    "Someone is blackmailing me online",
    "How do I report cybercrime in Pakistan?",
]


def welcome() -> None:
    groq_key = st.secrets.get("GROQ_API_KEY", "")
    groq_ready = bool(groq_key) and "your_groq_key" not in groq_key
    supabase_ok = is_supabase_configured()
    hero(
        "🛡️ CyberSahaara PK",
        "Tell me what happened, or paste a message or link. I will pick the right tool and "
        "walk you through the next steps.",
        [
            ("Privacy mode: zero collection", True),
            ("Supabase: connected" if supabase_ok else "Supabase: offline fallback", supabase_ok),
            ("AI assistant: ready" if groq_ready else "AI assistant: key missing", groq_ready),
        ],
    )

    section_label("Tools")
    for col, (icon, name, blurb, path) in zip(st.columns(4), MODULES):
        with col:
            module_card(icon, name, blurb)
            st.page_link(path, label="Open", icon=":material/arrow_forward:")

    section_label("Try asking")
    left, right = st.columns(2)
    for i, text in enumerate(EXAMPLES):
        (left if i % 2 == 0 else right).button(
            text, key=f"ex_{i}", on_click=queue_prompt, args=(text,), use_container_width=True
        )


render_main_chat(empty_state=welcome)

# Rendered after the chat so titles reflect the message that was just sent.
with st.sidebar:
    render_chat_history()
