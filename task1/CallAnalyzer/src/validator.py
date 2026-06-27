from datetime import datetime


class Validator:

    REQUIRED_FIELDS = [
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

    @staticmethod
    def validate(data: dict) -> dict:

        # -----------------------------
        # Required Fields
        # -----------------------------
        for field in Validator.REQUIRED_FIELDS:

            if field not in data:
                data[field] = "Unknown"

            if str(data[field]).strip() == "":
                data[field] = "Unknown"

            if str(data[field]).lower() == "none":
                data[field] = "Unknown"

        # -----------------------------
        # Budget Validation
        # -----------------------------
        budget = data.get("budget")

        if isinstance(budget, int):

            if budget < 1000:
                data["budget"] = "Unknown"

            elif budget > 500000:
                data["budget"] = "Unknown"

        # -----------------------------
        # Truck Year Validation
        # -----------------------------
        year = str(data.get("truck_age"))

        if year != "Unknown":

            current_year = datetime.now().year

            try:

                if "-" in year:

                    start, end = year.split("-")

                    if int(start) < 1980:
                        data["truck_age"] = "Unknown"

                    if int(end) > current_year:
                        data["truck_age"] = "Unknown"

                else:

                    if int(year) < 1980:
                        data["truck_age"] = "Unknown"

                    if int(year) > current_year:
                        data["truck_age"] = "Unknown"

            except:
                data["truck_age"] = "Unknown"

        # -----------------------------
        # Mileage Validation
        # -----------------------------
        mileage = data.get("truck_mileage")

        if isinstance(mileage, int):

            if mileage < 0:
                data["truck_mileage"] = "Unknown"

            elif mileage > 3000000:
                data["truck_mileage"] = "Unknown"

        # -----------------------------
        # Allowed Values
        # -----------------------------
        if data["finance_cash"] not in [
            "Finance",
            "Cash",
            "Unknown"
        ]:
            data["finance_cash"] = "Unknown"

        if data["trade_in"] not in [
            "Yes",
            "No",
            "Unknown"
        ]:
            data["trade_in"] = "Unknown"

        if data["preferred_contact"] not in [
            "Phone",
            "WhatsApp",
            "Email",
            "SMS",
            "Unknown"
        ]:
            data["preferred_contact"] = "Unknown"

        if data["lead_status"] not in [
            "Hot",
            "Warm",
            "Cold",
            "Unknown"
        ]:
            data["lead_status"] = "Unknown"

        return data