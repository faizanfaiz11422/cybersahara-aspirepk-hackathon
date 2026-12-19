import json
from pathlib import Path
from urllib.parse import urlparse

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "rb.gy", "cutt.ly", "is.gd"
}
RISKY_TLDS = {".tk", ".ml", ".ga", ".cf", ".gq", ".xyz", ".top", ".click", ".zip"}


def load_json_fallback(filename: str) -> list:
    path = DATA_DIR / filename
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def score_scam_text(text: str) -> dict:
    lowered = text.lower()
    patterns = load_json_fallback("scam_patterns.json")
    hits = []
    score = 0

    for item in patterns:
        pat = item.get("pattern", "").lower()
        if pat and pat in lowered:
            hits.append(item)
            score += 35 if item.get("risk") == "high" else 20

    if any(tok in lowered for tok in ["http://", "https://", "bit.ly", "tinyurl"]):
        score += 15

    level = "Low"
    if score >= 60:
        level = "High"
    elif score >= 30:
        level = "Medium"

    return {"score": min(score, 100), "level": level, "hits": hits}


def inspect_url_offline(raw_url: str) -> dict:
    candidate = raw_url.strip()
    if not candidate.startswith(("http://", "https://")):
        candidate = "http://" + candidate

    parsed = urlparse(candidate)
    host = (parsed.hostname or "").lower()
    flags = []
    risk = 0

    if not host:
        return {"host": "", "risk": 0, "level": "Unknown", "flags": ["Invalid URL format"]}

    if parsed.scheme == "http":
        flags.append("Uses unencrypted HTTP")
        risk += 20
    if host in SHORTENERS:
        flags.append("URL shortener hides final destination")
        risk += 30
    if host.replace(".", "").isdigit():
        flags.append("Uses raw IP address instead of domain")
        risk += 35
    if host.count("-") >= 2 or host.count(".") >= 3:
        flags.append("Complex subdomain/hyphen structure")
        risk += 20
    if any(host.endswith(tld) for tld in RISKY_TLDS):
        flags.append("High-abuse TLD")
        risk += 25
    if any(brand in host for brand in ["jazzcash", "easypaisa", "nadra", "fia", "bisp"]):
        flags.append("Contains sensitive PK institution keyword")
        risk += 25

    level = "Low" if risk < 30 else ("Medium" if risk < 60 else "High")
    return {"host": host, "risk": min(risk, 100), "level": level, "flags": flags}
