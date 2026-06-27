class QualityChecker:

    IMPORTANT_FIELDS = [

        "truck_make",
        "truck_age",
        "truck_mileage",
        "budget",
        "finance_cash",
        "preferred_contact",
        "lead_status"

    ]

    @staticmethod
    def analyze(data):

        report = {}

        missing = []

        score = 0

        total = len(QualityChecker.IMPORTANT_FIELDS)

        for field in QualityChecker.IMPORTANT_FIELDS:

            value = str(data.get(field, "Unknown")).strip()

            if value == "" or value == "Unknown":

                missing.append(field)

            else:

                score += 1

        completeness = round(score / total * 100)

        report["lead_completeness"] = completeness

        report["missing_fields"] = ", ".join(missing)

        if completeness >= 90:

            report["data_quality"] = "Excellent"

        elif completeness >= 70:

            report["data_quality"] = "Good"

        elif completeness >= 40:

            report["data_quality"] = "Average"

        else:

            report["data_quality"] = "Poor"

        return report