import streamlit as st
from services.supabase_client import is_supabase_configured

st.set_page_config(
    page_title="CyberSahaara PK",
    page_icon="???",
    layout="wide",
)

st.title("??? CyberSahaara PK")
st.caption("AI-Powered Digital Incident Navigator & Cyber Defense Hub")

col1, col2, col3 = st.columns(3)
col1.metric("Privacy Mode", "Zero-Collection")
col2.metric("Supabase", "Connected" if is_supabase_configured() else "Offline Fallback")
col3.metric("Groq RAG", "Ready" if st.secrets.get("GROQ_API_KEY") else "Missing Key")

st.info("Use the sidebar to open FraudShield, WebShield, ThreatShield, or Survivor Shield.")
