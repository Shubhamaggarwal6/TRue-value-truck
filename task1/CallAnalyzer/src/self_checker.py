import json
from ollama import chat
from config import MODEL


IMPORTANT_FIELDS = [
    "truck_make",
    "truck_age",
    "truck_mileage",
    "budget",
    "finance_cash",
    "trade_in",
    "preferred_contact",
    "lead_status",
    "next_action"
]


class SelfChecker:

    @staticmethod
    def needs_review(data):

        for field in IMPORTANT_FIELDS:

            value = str(data.get(field, "")).strip().lower()

            if value == "unknown":
                return True

        return False

    @staticmethod
    def verify(notes, data):

        unknown_fields = []

        for field in IMPORTANT_FIELDS:

            value = str(data.get(field, "")).strip().lower()

            if value == "unknown":
                unknown_fields.append(field)

        if len(unknown_fields) == 0:
            return data

        prompt = f"""
You are a CRM Quality Assurance AI.

Your task is ONLY to review the fields listed below.

Unknown Fields:

{', '.join(unknown_fields)}

Original Notes:

{notes}

Current JSON:

{json.dumps(data, indent=2)}

Rules

- Only update fields currently marked Unknown.
- Do NOT modify fields that already have values.
- Never guess.
- Use only information explicitly present in the notes.
- Return ONLY valid JSON.
"""

        response = chat(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            format="json",
            options={
                "temperature": 0
            }
        )

        return json.loads(response.message.content)