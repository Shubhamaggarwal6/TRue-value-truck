import re
from crm_dictionary import CRM_DICTIONARY


class CRMPreprocessor:

    @staticmethod
    def preprocess(notes: str):

        if notes is None:
            return ""

        text = str(notes)

        # ------------------------------------
        # Replace separators
        # ------------------------------------
        text = text.replace("///", "\n")

        # ------------------------------------
        # Lowercase
        # ------------------------------------
        text = text.lower()

        # ------------------------------------
        # Remove extra spaces
        # ------------------------------------
        text = re.sub(r"[ \t]+", " ", text)

        # ------------------------------------
        # Remove duplicate new lines
        # ------------------------------------
        text = re.sub(r"\n+", "\n", text)

        # ------------------------------------
        # Expand CRM abbreviations
        # ------------------------------------
        for short, full in CRM_DICTIONARY.items():

            pattern = r"\b" + re.escape(short) + r"\b"

            text = re.sub(
                pattern,
                full,
                text,
                flags=re.IGNORECASE
            )

        # ------------------------------------
        # Budget
        # 40k -> 40000
        # ------------------------------------
        text = re.sub(
            r'(\d+)\s*k\b',
            lambda x: str(int(x.group(1)) * 1000),
            text,
            flags=re.IGNORECASE
        )

        # ------------------------------------
        # Mileage
        # 1.2 million
        # ------------------------------------
        text = re.sub(
            r'(\d+(\.\d+)?)\s*million',
            lambda x: str(int(float(x.group(1)) * 1000000)),
            text,
            flags=re.IGNORECASE
        )

        # ------------------------------------
        # 700k kms
        # ------------------------------------
        text = re.sub(
            r'(\d+)\s*000\s*kilometres',
            lambda x: x.group(1) + "000 kilometres",
            text
        )

        # ------------------------------------
        # Common Follow-up phrases
        # ------------------------------------
        replacements = {

            "did not pick up":
                "Customer did not answer the call.",

            "no answer":
                "Customer did not answer the call.",

            "busy":
                "Customer phone was busy.",

            "call back":
                "Call customer again.",

            "next week":
                "Follow up next week.",

            "tomorrow":
                "Follow up tomorrow."
        }

        for k, v in replacements.items():
            text = text.replace(k, v)

        # ------------------------------------
        # Remove duplicate lines
        # ------------------------------------
        lines = []

        for line in text.split("\n"):

            line = line.strip()

            if line == "":
                continue

            if line not in lines:
                lines.append(line)

        text = "\n".join(lines)

        return text