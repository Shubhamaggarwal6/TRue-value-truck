import re


class Standardizer:

    @staticmethod
    def standardize(data: dict) -> dict:

        data["truck_make"] = Standardizer.clean_truck_make(
            data.get("truck_make", "")
        )

        data["truck_age"] = Standardizer.clean_truck_age(
            data.get("truck_age", "")
        )

        data["truck_mileage"] = Standardizer.clean_mileage(
            data.get("truck_mileage", "")
        )

        data["truck_hp"] = Standardizer.clean_hp(
            data.get("truck_hp", "")
        )

        data["budget"] = Standardizer.clean_budget(
            data.get("budget", "")
        )

        data["finance_cash"] = Standardizer.clean_finance(
            data.get("finance_cash", "")
        )

        data["trade_in"] = Standardizer.clean_yes_no(
            data.get("trade_in", "")
        )

        data["preferred_contact"] = Standardizer.clean_contact(
            data.get("preferred_contact", "")
        )

        data["lead_status"] = Standardizer.clean_status(
            data.get("lead_status", "")
        )

        return data

    @staticmethod
    def clean_truck_make(value):

        if not value:
            return "Unknown"

        value = value.lower()

        makes = {

            "volvo": "Volvo",

            "freightliner": "Freightliner",

            "kenworth": "Kenworth",

            "peterbilt": "Peterbilt",

            "mack": "Mack",

            "international": "International",

            "western star": "Western Star"

        }

        for key in makes:

            if key in value:

                return makes[key]

        return value.title()

    @staticmethod
    def clean_budget(value):

        if not value:
            return "Unknown"

        value = str(value).lower()

        value = value.replace(",", "")

        value = value.replace("$", "")

        value = value.replace("usd", "")

        value = value.strip()

        # Keep qualifier wording while normalizing numbers
        if re.search(r"\bunder\s+\d+", value):
            number = re.findall(r"\d+(?:\.\d+)?", value)
            if number:
                n = float(number[0])
                n_val = int(n * 1000 if "k" in value and n < 1000 else n)
                return f"Under {n_val}"

        if re.search(r"\bmore\s+than\s+\d+", value) or re.search(r"\b(over|above)\s+\d+", value):
            number = re.findall(r"\d+(?:\.\d+)?", value)
            if number:
                n = float(number[0])
                n_val = int(n * 1000 if "k" in value and n < 1000 else n)
                return f"More than {n_val}"

        if re.search(r"\d+\s*-\s*\d+", value):

            parts = re.findall(r"\d+(?:\.\d+)?", value)

            if len(parts) >= 2:

                start = float(parts[0])
                end = float(parts[1])

                if "k" in value:
                    if start < 1000:
                        start *= 1000
                    if end < 1000:
                        end *= 1000

                return f"{int(start)}-{int(end)}"

        if "k" in value:

            try:

                return int(float(value.replace("k", "")) * 1000)

            except:

                return value

        digits = re.findall(r"\d+", value)

        if digits:

            return int("".join(digits))

        return value

    @staticmethod
    def clean_mileage(value):

        if not value:
            return "Unknown"

        value = str(value).lower()

        value = value.replace(",", "")

        value = value.replace("miles", "")

        value = value.strip()

        if re.search(r"\d+\s*-\s*\d+", value):
            parts = re.findall(r"\d+(?:\.\d+)?", value)
            if len(parts) >= 2:
                start = float(parts[0])
                end = float(parts[1])

                if "k" in value:
                    if start < 1000:
                        start *= 1000
                    if end < 1000:
                        end *= 1000

                return f"{int(start)}-{int(end)}"

        if "million" in value:

            number = re.findall(r"\d+\.?\d*", value)

            if number:

                return int(float(number[0]) * 1000000)

        if "k" in value:

            number = re.findall(r"\d+\.?\d*", value)

            if number:

                return int(float(number[0]) * 1000)

        number = re.findall(r"\d+", value)

        if number:

            return int(number[0])

        return value

    @staticmethod
    def clean_hp(value):

        if value in (None, "", "Unknown"):
            return "Unknown"

        value = str(value).lower().replace(",", "").strip()

        digits = re.findall(r"\d{2,4}", value)
        if digits:
            return int(digits[0])

        return "Unknown"

    @staticmethod
    def clean_truck_age(value):

        if not value:
            return "Unknown"

        value = str(value)

        years = re.findall(r"20\d\d", value)

        if len(years) == 1:

            return years[0]

        if len(years) >= 2:

            return f"{years[0]}-{years[1]}"

        return value

    @staticmethod
    def clean_finance(value):

        value = str(value).lower()

        if "finance" in value:

            return "Finance"

        if "loan" in value:

            return "Finance"

        if "cash" in value:

            return "Cash"

        return "Unknown"

    @staticmethod
    def clean_yes_no(value):

        value = str(value).lower()

        if value in ["yes", "y", "true"]:

            return "Yes"

        if value in ["no", "n", "false"]:

            return "No"

        return "Unknown"

    @staticmethod
    def clean_contact(value):

        value = str(value).lower()

        if "whatsapp" in value:

            return "WhatsApp"

        if "phone" in value:

            return "Phone"

        if "call" in value:

            return "Phone"

        if "email" in value:

            return "Email"

        if "text" in value:

            return "SMS"

        return "Unknown"

    @staticmethod
    def clean_status(value):

        value = str(value).lower()

        if "hot" in value:

            return "Hot"

        if "warm" in value:

            return "Warm"

        if "cold" in value:

            return "Cold"

        return "Unknown"