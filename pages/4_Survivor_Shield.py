from services.chat_service import render_module_chat
import streamlit as st
from services.security_checks import load_json_fallback
from services.supabase_client import get_supabase_client

st.set_page_config(page_title="Survivor Shield — CyberSahaara PK", page_icon="🤝")
st.title("🤝 Survivor Shield")
render_module_chat("Survivor Shield")
st.info(
    "**Official Reporting (NCCIA Pakistan)**  \n"
    "- Helpline: `1799` | Portal: [complaint.nccia.gov.pk](https://complaint.nccia.gov.pk) | Main site: [nccia.gov.pk](https://www.nccia.gov.pk)  \n"
    "- Immediate physical danger: call **Police 15**"
)

st.caption("Immediate support contacts and evidence-preservation checklist. No personal data is collected.")

client = get_supabase_client()

st.subheader("Verified Helplines & Support")
orgs = []
if client is not None:
    try:
        orgs = client.table("support_organisations").select("*").execute().data or []
    except Exception:
        orgs = []
if not orgs:
    orgs = load_json_fallback("support_organisations.json")

for org in orgs:
    name = org.get("name", "Support Service")
    helpline = org.get("helpline", "N/A")
    website = org.get("website", "")
    line = f"**{name}** — Helpline: `{helpline}`"
    if website:
        line += f" | [{website}]({website})"
    st.markdown(f"- {line}")

st.subheader("Evidence Preservation Checklist")
items = []
if client is not None:
    try:
        rows = client.table("evidence_checklist").select("*").execute().data or []
        items = [r.get("item_text") or r.get("description") or str(r) for r in rows]
    except Exception:
        items = []
if not items:
    items = load_json_fallback("evidence_checklist.json")

done_count = sum(st.checkbox(step, key=f"ev_{i}") for i, step in enumerate(items))
st.progress(done_count / len(items) if items else 0.0, text=f"{done_count}/{len(items)} steps completed")

