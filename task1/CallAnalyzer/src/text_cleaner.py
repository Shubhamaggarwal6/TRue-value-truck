import re


class TextCleaner:

    ABBREVIATIONS = {

        # Truck Makes
        "frht": "Freightliner",
        "cas": "Cascadia",
        "kw": "Kenworth",
        "intl": "International",
        "volvo": "Volvo",
        "mack": "Mack",
        "peter": "Peterbilt",

        # Business
        "fin": "Finance",
        "wtsp": "WhatsApp",
        "oo": "Owner Operator",

        # Units
        "kms": "kilometres",
        "km": "kilometres",
        "hp": "horsepower"
    }

    @staticmethod
    def clean(notes: str):

        if not notes:
            return ""

        # ---------------------------------
        # Replace separators
        # ---------------------------------

        notes = notes.replace("///", "\n")

        # ---------------------------------
        # Lowercase for matching
        # ---------------------------------

        text = notes.lower()

        # ---------------------------------
        # Expand abbreviations
        # ---------------------------------

        for short, full in TextCleaner.ABBREVIATIONS.items():

            pattern = r"\b" + re.escape(short) + r"\b"

            text = re.sub(pattern, full, text)

        # ---------------------------------
        # Remove duplicate spaces
        # ---------------------------------

        text = re.sub(r"[ ]+", " ", text)

        # ---------------------------------
        # Remove duplicate blank lines
        # ---------------------------------

        text = re.sub(r"\n+", "\n", text)

        # ---------------------------------
        # Normalize Budget
        # ---------------------------------

        text = re.sub(
            r"(\d+)\s*k\b",
            lambda m: str(int(m.group(1)) * 1000),
            text
        )

        # ---------------------------------
        # Normalize Mileage
        # ---------------------------------

        text = re.sub(
            r"(\d+)\s*m\b",
            lambda m: str(int(m.group(1)) * 1000000),
            text
        )

        # ---------------------------------
        # Remove strange characters
        # ---------------------------------

        text = re.sub(
            r"[^\w\s$.,:/()-]",
            " ",
            text
        )

        return text.strip()