import pandas as pd


class DuplicateDetector:

    @staticmethod
    def normalize(value):

        if pd.isna(value):
            return ""

        return (
            str(value)
            .lower()
            .strip()
            .replace(" ", "")
        )

    @staticmethod
    def detect(df):

        duplicate_status = []

        seen = {}

        for _, row in df.iterrows():

            name = DuplicateDetector.normalize(row.get("Customer Name"))
            email = DuplicateDetector.normalize(row.get("Email"))
            location = DuplicateDetector.normalize(row.get("Location"))

            # Highest priority → Email
            if email:

                key = ("email", email)

            # Second priority → Name + Location
            elif name and location:

                key = ("name_location", f"{name}_{location}")

            # Third priority → Name only
            elif name:

                key = ("name", name)

            else:

                duplicate_status.append("Unknown")
                continue

            if key in seen:

                duplicate_status.append("Yes")

            else:

                duplicate_status.append("No")
                seen[key] = True

        df["Duplicate"] = duplicate_status

        return df