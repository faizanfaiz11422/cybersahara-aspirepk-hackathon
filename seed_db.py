import json
from pathlib import Path
import tomllib
from supabase import create_client

secrets = tomllib.loads(Path(".streamlit/secrets.toml").read_text(encoding="utf-8"))
client = create_client(secrets["SUPABASE_URL"], secrets["SUPABASE_KEY"])

def load_json(name):
    return json.loads((Path("data") / name).read_text(encoding="utf-8"))

# 1. threat_indicators
for row in load_json("threat_indicators.json"):
    try:
        client.table("threat_indicators").insert(row).execute()
    except Exception as e:
        print("threat_indicators skip:", e)

# 2. support_organisations
for row in load_json("support_organisations.json"):
    try:
        client.table("support_organisations").insert(row).execute()
    except Exception as e:
        print("support_organisations skip:", e)

# 3. evidence_checklist
for idx, text in enumerate(load_json("evidence_checklist.json"), start=1):
    try:
        client.table("evidence_checklist").insert(
            {"item_text": text, "sort_order": idx}
        ).execute()
    except Exception as e:
        print("evidence_checklist skip:", e)

print("Seeding complete.")
