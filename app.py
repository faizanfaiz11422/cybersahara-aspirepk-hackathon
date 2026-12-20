import streamlit as st

from services.ui import inject_css

st.set_page_config(
    page_title="CyberSahaara PK",
    page_icon="🛡️",
    layout="wide",
)
inject_css()

pages = [
    st.Page("home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/1_FraudShield.py", title="FraudShield", icon="🚨"),
    st.Page("pages/2_WebShield.py", title="WebShield", icon="🌐"),
    st.Page("pages/3_ThreatShield.py", title="ThreatShield", icon="🔎"),
    st.Page("pages/4_Survivor_Shield.py", title="Survivor Shield", icon="🤝"),
]

# Needs Streamlit 1.46 or newer for position="top".
st.navigation(pages, position="top").run()
