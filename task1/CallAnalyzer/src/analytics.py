import pandas as pd


class Analytics:

    @staticmethod
    def calculate(df):

        result = {}

        result["Total Leads"] = len(df)

        result["Hot Leads"] = (
            df["Status"] == "Hot"
        ).sum()

        result["Warm Leads"] = (
            df["Status"] == "Warm"
        ).sum()

        result["Cold Leads"] = (
            df["Status"] == "Cold"
        ).sum()

        result["Finance"] = (
            df["Finance/Cash"] == "Finance"
        ).sum()

        result["Cash"] = (
            df["Finance/Cash"] == "Cash"
        ).sum()

        result["Duplicates"] = (
            df["Duplicate"] == "Yes"
        ).sum()

        result["Average Budget"] = pd.to_numeric(
            df["Budget ($)"],
            errors="coerce"
        ).mean()

        return result