from services.chat_service import render_module_chat
import fitz
import streamlit as st
from services.rag_service import generate_guidance, embed_query
from services.supabase_client import get_supabase_client

st.set_page_config(page_title="ThreatShield — CyberSahaara PK", page_icon="🔎")
st.title("🔎 ThreatShield")
render_module_chat("ThreatShield")
st.caption("Ask Pakistan cyber-law & incident questions, or index advisory PDFs into your knowledge base.")

tab_qa, tab_ingest = st.tabs(["Ask Guidance", "Ingest PDF Advisory"])

with tab_qa:
    q = st.text_area("Ask a cyber safety or reporting question", height=110)
    if st.button("Get Guidance", type="primary"):
        if not q.strip():
            st.warning("Enter a question first.")
        else:
            with st.spinner("Retrieving context..."):
                reply, chunks = generate_guidance(q, module_name="ThreatShield")
            st.markdown(reply)
            if chunks:
                with st.expander(f"Retrieved Chunks ({len(chunks)})"):
                    for c in chunks:
                        st.write(c.get("content", ""))

with tab_ingest:
    uploaded = st.file_uploader("Upload advisory PDF", type=["pdf"])
    title = st.text_input("Source Title", placeholder="PECA / FIA Advisory 2026")
    if st.button("Chunk & Index") and uploaded is not None:
        doc = fitz.open(stream=uploaded.read(), filetype="pdf")
        full_text = "\n".join(page.get_text() for page in doc)
        chunks = [full_text[i:i+900] for i in range(0, len(full_text), 750) if full_text[i:i+900].strip()]
        client = get_supabase_client()
        if client is None:
            st.warning("Supabase not configured; parsed chunks locally only.")
            st.info(f"Extracted {len(chunks)} chunks.")
        else:
            src = client.table("knowledge_sources").insert(
                {"title": title or uploaded.name, "source_type": "pdf"}
            ).execute()
            src_id = src.data[0]["id"] if src.data else None
            rows = [
                {
                    "source_id": src_id,
                    "chunk_index": idx,
                    "content": ch,
                    "embedding": embed_query(ch),
                }
                for idx, ch in enumerate(chunks[:25])
            ]
            if rows:
                client.table("knowledge_chunks").insert(rows).execute()
            st.success(f"Indexed {len(rows)} chunks into Supabase.")

