import pandas as pd
from config import *

def load_data():

    df = pd.read_excel(
        INPUT_FILE,
        sheet_name=SHEET_NAME,
        header=HEADER_ROW-1
    )

    df.columns = df.columns.str.strip()

    if len(df) > 0 and str(df.iloc[0].get("Sr. no", "")).strip().lower() == "sr. no":
        df = df.iloc[1:].reset_index(drop=True)

    return df