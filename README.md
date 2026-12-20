<div align="center">

# 🛡️ CyberSahaara PK

**A Privacy-First Cybersecurity Triage & Pakistan Cyber-Law RAG Assistant**

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://cybersaharapk.streamlit.app/) [![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/) [![Supabase](https://img.shields.io/badge/Supabase-pgvector-3FCF8E?style=flat-square&logo=supabase&logoColor=white)](https://supabase.com/) [![Groq](https://img.shields.io/badge/Groq-openai%2Fgpt--oss--120b-F55036?style=flat-square)](https://groq.com/) [![Privacy First](https://img.shields.io/badge/Privacy-Zero%20Collection-2DD4BF?style=flat-square)](#privacy--security-architecture)

<br />

**[🚀 Launch Live App](https://cybersaharapk.streamlit.app/)** • **[✨ Features](#key-features)** • **[🏗️ Architecture](#architecture)** • **[⚙️ Local Setup](#local-setup)** • **[🚨 Emergency Channels](#official-reporting-channels-pakistan)**

---

</div>

## Overview

**CyberSahaara PK** is an AI-powered cybersecurity assistant built specifically for the Pakistani digital ecosystem. Whether someone has received a scam SMS, clicked a suspicious link, faced online harassment, or needs to navigate **PECA 2016 / 2025 Amendment** reporting procedures, CyberSahaara PK automatically routes the conversation to the right module, runs deterministic offline checks, retrieves verified Pakistani legal and advisory context via **RAG**, and guides users step by step—in **English**, **Roman Urdu**, or **Urdu script**.

---

## Key Features

### 🤖 Intelligent Auto-Routed Multi-Chat

* **Context-Aware Routing:** Every message on the Home screen is automatically routed to the appropriate shield module using an LLM router with a resilient keyword-based fallback.
* **Session-Only History:** Multiple concurrent chat threads live strictly in `st.session_state` with sidebar management (`New Chat`, switch, delete, clear all). Refreshing the page wipes everything.
* **Guided Triage:** Vague incident reports (*"I was scammed"*, *"Someone is bothering me"*) trigger a calm clarifying question with tappable quick-reply options before issuing actionable steps.
* **Multilingual Support:** Automatically detects and responds in **English**, **Roman Urdu**, or **Urdu script**.

### 🛡️ Four Specialized Shield Modules

| Module | Purpose | Core Capabilities |
| :--- | :--- | :--- |
| **🚨 FraudShield** | Scam SMS, WhatsApp & call triage | Pattern scoring for JazzCash, Easypaisa, BISP, OTP & prize scams; financial freeze & account takeover checklists; RAG-backed recovery steps. |
| **🌐 WebShield** | Link, domain & phone inspection | Offline heuristic URL risk analysis (`0–100`), lookalike/shortener flags, and threat-indicator matching against Supabase / local JSON fallbacks. |
| **🔎 ThreatShield** | Cyber law & incident reporting | Grounded RAG answers from curated Pakistani cyber laws, CERT rules, regulations, and official reporting workflows. |
| **🤝 Survivor Shield** | Harassment, blackmail & image abuse | Calm, trauma-informed guidance; verified helpline directory including **NCCIA (`1799`)**; interactive evidence-preservation checklist with progress tracking. |

### 📚 Curated Pakistan Knowledge Base (RAG)

Powered by **20+ verified Pakistani cyber-law and advisory PDFs** ingested into **Supabase `pgvector`** (`BAAI/bge-small-en-v1.5`, 384-dim embeddings), including:

* **Prevention of Electronic Crimes Act (PECA) 2016** & **2025 Amendment**
* **National Cyber Crime Investigation Agency (NCCIA)** official mandate, reporting portal, and categories
* **National Cyber Security Policy 2021** & **CERT Rules 2023**
* **Pakistan Cybersecurity Regulations & Standards Guide**
* **Protection Against Harassment of Women at the Workplace Act 2010**
* **PDPB-2021 Submission by Digital Rights Foundation (DRF)** & national IT security guidebooks

---

## Architecture

```text
User Message (English / Roman Urdu / Urdu)
   │
   ▼
[PII Redaction Layer] ── Masks CNICs, Emails, & Card-like Numbers
   │
   ▼
[Module Router] ──────── LLM Router + Keyword Fallback
   ├── FraudShield ──▶ Scam Pattern Scoring + Link Checks + Support Directory
   ├── WebShield   ──▶ Offline URL Inspection + Threat Indicator Lookup
   ├── ThreatShield ─▶ Vector Search (pgvector) on Pakistani Cyber Law
   └── Survivor Shield ▶ Verified Helplines + Evidence Checklist
   │
   ▼
[Groq LLM: openai/gpt-oss-120b]
   └── Grounded, concise response + Sources + Quick-Reply Options
```

### Tech Stack

* **Frontend:** [Streamlit](https://streamlit.io/) (`st.navigation` top bar, custom dark theme via `.streamlit/config.toml` & CSS)
* **Vector Database:** [Supabase](https://supabase.com/) (PostgreSQL + `pgvector` + Row-Level Security)
* **Embeddings:** [FastEmbed](https://github.com/qdrant/fastembed) (`BAAI/bge-small-en-v1.5`, 384 dimensions)
* **LLM Inference:** [Groq](https://groq.com/) (`openai/gpt-oss-120b` for grounded answers, `llama-3.1-8b-instant` for fast routing)
* **Offline Resilience:** Local JSON fallbacks (`data/`) ensure threat indicators, helplines, and checklists work even if Supabase is unreachable.

---

## Privacy & Security Architecture

* **Zero Data Collection:** No login required, no analytics, and **no user chat messages are ever stored in Supabase**.
* **Automated PII Redaction:** Before any text reaches an external LLM, regex filters strip:
  * Pakistani **CNIC numbers** (`XXXXX-XXXXXXX-X`)
  * **Email addresses**
  * **Card / long account numbers** (13–19 digits)
* **Strict Grounding Guardrails:** The assistant is explicitly instructed never to invent phone numbers, portals, or legal sections, and never to ask users for OTPs, passwords, CNICs, or private media.
* **Least-Privilege Deployment:** The deployed Streamlit app runs strictly with Supabase's public `anon` key under RLS. Ingestion requires a separate, local-only `service_role` key that is never committed.

---

## Project Structure

```text
cybersahaara-pk/
├── .streamlit/
│   ├── config.toml              # Dark teal theme configuration
│   └── secrets.toml             # Local API keys (gitignored)
├── app.py                       # Entry point, CSS injection & top navigation
├── home.py                      # Main auto-routed chat & welcome hero
├── pages/
│   ├── 1_FraudShield.py         # Scam message & fraud triage module
│   ├── 2_WebShield.py           # Link, domain & phone checker
│   ├── 3_ThreatShield.py        # Cyber law & advisory module
│   └── 4_Survivor_Shield.py     # Support directory, NCCIA & evidence checklist
├── services/
│   ├── chat_service.py          # Multi-chat state, redaction, routing & LLM calls
│   ├── rag_service.py           # FastEmbed + Supabase pgvector retrieval
│   ├── security_checks.py       # Offline URL/scam heuristics & JSON fallback loader
│   ├── supabase_client.py       # Safe Supabase client initialization
│   └── ui.py                    # Shared CSS theme & HTML components
├── data/                        # Offline JSON fallbacks (helplines, checklists, indicators)
└── documents/                   # Curated Pakistan cyber-law & advisory PDFs
```

---

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/faizanfaiz11422/cybersahara-aspirepk-hackathon.git
cd cybersahara-aspirepk-hackathon
```

### 2. Create a virtual environment & install dependencies

```bash
python -m venv venv
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure secrets

Create `.streamlit/secrets.toml` (never commit this file):

```toml
SUPABASE_URL = "https://<your-project>.supabase.co"
SUPABASE_KEY = "<your-supabase-anon-key>"
GROQ_API_KEY = "<your-groq-api-key>"
```

### 4. Run the app

```bash
streamlit run app.py
```

---

## Official Reporting Channels (Pakistan)

| Service | Channel | Use Case |
| :--- | :--- | :--- |
| **Police Emergency** | `15` | Immediate physical danger |
| **NCCIA Cybercrime Helpline** | `1799` | Official cybercrime reporting by phone |
| **NCCIA Complaint Portal** | [complaint.nccia.gov.pk](https://complaint.nccia.gov.pk) | Lodge formal cybercrime complaints with evidence |
| **NCCIA Official Website** | [nccia.gov.pk](https://www.nccia.gov.pk/) | Guidance, categories, and public advisories |

---

## Disclaimer

> **CyberSahaara PK** is an informational and triage assistant. It is **not** a law enforcement agency, legal counsel, or emergency counseling service. Always verify legal procedures and submit formal complaints through official channels.

<div align="center"> <br /> <a href="https://cybersaharapk.streamlit.app/"> <img src="https://img.shields.io/badge/Try%20CyberSahaara%20PK%20Now-2DD4BF?style=for-the-badge&logo=streamlit&logoColor=0B1220" alt="Try CyberSahaara PK Now" /> </a> </div>