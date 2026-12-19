import streamlit as st
from services.chat_service import render_main_chat
from services.supabase_client import is_supabase_configured

st.set_page_config(
    page_title="CyberSahaara PK",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ CyberSahaara PK")
st.caption("AI-Powered Digital Incident Navigator & Cyber Defense Hub")

# Same placeholder check that rag_service and chat_service use for the Groq key.
groq_key = st.secrets.get("GROQ_API_KEY", "")
groq_ready = bool(groq_key) and "your_groq_key" not in groq_key

col1, col2, col3 = st.columns(3)
col1.metric("Privacy Mode", "Zero-Collection")
col2.metric("Supabase", "Connected" if is_supabase_configured() else "Offline Fallback")
col3.metric("Groq RAG", "Ready" if groq_ready else "Missing Key")

st.info("Chat below, or use the sidebar to open FraudShield, WebShield, ThreatShield, or Survivor Shield.")

render_main_chat()