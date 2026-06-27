class Report:

    @staticmethod
    def generate(df):

        print("\n" + "=" * 60)
        print("PROCESSING REPORT")
        print("=" * 60)

        print(f"Total Leads        : {len(df)}")

        if "Duplicate" in df.columns:
            print(f"Duplicates         : {(df['Duplicate'] == 'Yes').sum()}")

        if "Data Quality" in df.columns:
            print(f"Excellent          : {(df['Data Quality'] == 'Excellent').sum()}")
            print(f"Good               : {(df['Data Quality'] == 'Good').sum()}")
            print(f"Average            : {(df['Data Quality'] == 'Average').sum()}")
            print(f"Poor               : {(df['Data Quality'] == 'Poor').sum()}")

        print("=" * 60)