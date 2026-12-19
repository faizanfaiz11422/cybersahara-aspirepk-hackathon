import streamlit as st
from groq import Groq
from services.supabase_client import get_supabase_client

_EMBEDDER = None


def _get_embedder():
    global _EMBEDDER
    if _EMBEDDER is None:
        from fastembed import TextEmbedding
        _EMBEDDER = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
    return _EMBEDDER


def embed_query(text: str) -> list[float]:
    vec = next(_get_embedder().embed([text]))
    return [float(x) for x in vec]


def retrieve_context(query: str, k: int = 4) -> list[dict]:
    client = get_supabase_client()
    if client is None:
        return []
    try:
        emb = embed_query(query)
        res = client.rpc(
            "match_knowledge_chunks",
            {"query_embedding": emb, "match_count": k},
        ).execute()
        return res.data or []
    except Exception:
        return []


def generate_guidance(query: str, module_name: str = "General") -> tuple[str, list[dict]]:
    api_key = st.secrets.get("GROQ_API_KEY", "")
    chunks = retrieve_context(query)
    if not api_key or "your_groq_key" in api_key:
        return (
            "Groq API key not configured yet. Add `GROQ_API_KEY` to `.streamlit/secrets.toml`.",
            chunks,
        )

    context_block = "\n\n".join(
        f"[{i+1}] {c.get('content', '')}" for i, c in enumerate(chunks)
    ) or "No remote chunks retrieved; rely on general Pakistan cyber safety guidance."

    client = Groq(api_key=api_key)
    resp = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are CyberSahaara PK, a privacy-first cyber safety assistant for Pakistan. "
                    "Give concise, actionable steps. Never ask for PII, CNIC, OTPs, or passwords. "
                    f"Active module: {module_name}."
                ),
            },
            {
                "role": "user",
                "content": f"Context:\n{context_block}\n\nQuestion: {query}",
            },
        ],
    )
    return resp.choices[0].message.content, chunks
