import re


class ContextBuilder:

    @staticmethod
    def build(notes: str):

        if not notes:
            return ""

        text = str(notes)

        # Replace /// with separate updates
        text = text.replace("///", "\n\nUpdate:\n")

        # Customer shorthand
        replacements = {

            "cus": "Customer",

            "looking for": "Customer is looking for",

            "under": "Maximum budget",

            "less than": "Maximum budget",

            "finance": "Customer prefers finance.",

            "cash": "Customer prefers cash payment.",

            "whatsapp": "Preferred contact: WhatsApp.",

            "call": "Preferred contact: Phone.",

            "did not pick up": "Customer did not answer the call.",

            "no answer": "Customer did not answer the call.",

            "trade": "Customer has a trade-in vehicle.",

            "owner operator": "Customer is an owner operator.",

            "oo": "Customer is an owner operator."
        }

        for old, new in replacements.items():
            text = re.sub(
                r"\b" + re.escape(old) + r"\b",
                new,
                text,
                flags=re.IGNORECASE
            )

        return text