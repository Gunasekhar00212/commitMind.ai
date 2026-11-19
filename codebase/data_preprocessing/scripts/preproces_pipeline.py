import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[3] / "knowledge"
src = root / "raw_data/commits_diff_data.jsonl"
dst = root / "processed_data/LLM_KNOWLEDGE.jsonl"

SECRETS = re.compile("|".join([
    r"""\bapi[_-]?key\b\s*[:=]\s*["'][^"']{8,}["']""",
    r"""\b(?:access|auth)[_-]?token\b\s*[:=]\s*["'][^"']{8,}["']""",
    r"""\bpassword\b\s*[:=]\s*["'][^"']{6,}["']""",
    r"\bgh[pousr]_[A-Za-z0-9]{30,}\b",
    r"\bAKIA[0-9A-Z]{16}\b",
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    r"""\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?)://[^\s'"]+""",
    r"""\bBearer\s+[A-Za-z0-9._~+/=-]{12,}""",
]), re.IGNORECASE)

def ok(r):
    msg, diff = r.get("message"), r.get("diff")
    return (isinstance(msg, str) and isinstance(diff, str)
            and msg.strip() and diff.strip()
            and len(msg.split()) >= 2
            and not SECRETS.search(msg + "\n" + diff))

dst.parent.mkdir(parents=True, exist_ok=True)
seen = set()
with src.open(encoding="utf-8") as f, dst.open("w", encoding="utf-8") as out:
    for line in f:
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not ok(r) or r.get("sha") in seen:
            continue
        seen.add(r.get("sha"))
        diff = r["diff"].replace("\r\n", "\n").replace("\r", "\n")
        out.write(json.dumps({"message": r["message"].strip(), "diff": diff}) + "\n")