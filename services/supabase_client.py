import streamlit as st
from supabase import create_client, Client


def get_supabase_client() -> Client | None:
    url = st.secrets.get("SUPABASE_URL", "")
    key = st.secrets.get("SUPABASE_KEY", "")
    if not url or not key or "your-project" in url:
        return None
    return create_client(url, key)


def is_supabase_configured() -> bool:
    return get_supabase_client() is not None
