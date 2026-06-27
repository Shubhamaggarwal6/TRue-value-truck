import json
from pathlib import Path
from datetime import datetime

FEEDBACK_FILE = Path("data") / "feedback_examples.jsonl"
FEEDBACK_FILE.parent.mkdir(parents=True, exist_ok=True)


def append_example(notes: str, final_data: dict, source: str = "auto"):
    entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "notes": notes,
        "final": final_data,
        "source": source,
    }

    with FEEDBACK_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def load_recent(limit: int = 5):
    if not FEEDBACK_FILE.exists():
        return []

    lines = FEEDBACK_FILE.read_text(encoding="utf-8").strip().splitlines()
    if not lines:
        return []

    entries = [json.loads(l) for l in lines[-limit:]]
    return entries


def build_prompt_examples(limit: int = 5) -> str:
    entries = load_recent(limit)
    if not entries:
        return ""

    parts = ["# Examples of prior notes and resolved extraction (useful for context):\n"]

    for e in entries:
        note = e.get("notes", "")
        final = e.get("final", {})
        parts.append(f"Note: {note}\nResolved: {json.dumps(final, ensure_ascii=False)}\n---\n")

    return "\n".join(parts)
