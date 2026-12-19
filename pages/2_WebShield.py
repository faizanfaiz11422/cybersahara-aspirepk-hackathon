from services.chat_service import render_module_chat
import streamlit as st
from services.security_checks import inspect_url_offline, load_json_fallback
from services.supabase_client import get_supabase_client

st.set_page_config(page_title="WebShield — CyberSahaara PK", page_icon="🌐")
st.title("🌐 WebShield")
render_module_chat("WebShield")
st.caption("Inspect suspicious links, domains, and phone indicators offline with threat-list checks.")

url_input = st.text_input("Enter URL, domain, or phone indicator", placeholder="http://bit.ly/fake-bisp-2026")

if st.button("Inspect Indicator", type="primary"):
    if not url_input.strip():
        st.warning("Enter a URL or indicator first.")
    else:
        res = inspect_url_offline(url_input)
        st.metric("Risk Level", f"{res['level']} ({res['risk']}/100)")
        st.write(f"**Host:** `{res['host'] or 'N/A'}`")

        if res["flags"]:
            st.write("**Heuristic flags:**")
            for f in res["flags"]:
                st.write(f"- {f}")

        indicators = []
        client = get_supabase_client()
        if client is not None:
            try:
                rows = client.table("threat_indicators").select("*").execute().data or []
                indicators = rows
            except Exception:
                indicators = []
        if not indicators:
            indicators = load_json_fallback("threat_indicators.json")

        needle = url_input.strip().lower()
        matches = [
            row for row in indicators
            if needle in str(row.get("indicator", "")).lower()
            or (res["host"] and res["host"] in str(row.get("indicator", "")).lower())
        ]
        if matches:
            st.error("Matched known indicator(s):")
            st.dataframe(matches, use_container_width=True)
        else:
            st.info("No exact match in local/Supabase threat indicators.")

