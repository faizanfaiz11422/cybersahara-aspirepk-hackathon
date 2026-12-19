from services.chat_service import render_module_chat
import streamlit as st
from services.security_checks import score_scam_text
from services.rag_service import generate_guidance

st.set_page_config(page_title="FraudShield — CyberSahaara PK", page_icon="🚨")
st.title("🚨 FraudShield")
render_module_chat("FraudShield")
st.caption("Detect financial, wallet, BISP, and OTP lures without storing message content.")

msg = st.text_area("Paste suspicious SMS / WhatsApp / call script", height=140)
ask_rag = st.checkbox("Include RAG-backed next steps", value=True)

if st.button("Analyze Message", type="primary"):
    if not msg.strip():
        st.warning("Paste a message first.")
    else:
        res = score_scam_text(msg)
        st.metric("Risk Level", f"{res['level']} ({res['score']}/100)")
        if res["hits"]:
            st.write("**Matched indicators:**")
            for h in res["hits"]:
                st.write(f"- `{h['pattern']}` ({h['risk']}) — {h['reason']}")
        if ask_rag:
            with st.spinner("Generating guidance..."):
                reply, _ = generate_guidance(
                    f"User flagged a {res['level']}-risk message ({res['score']}/100). What immediate steps should they take?",
                    module_name="FraudShield",
                )
            st.markdown(reply)

