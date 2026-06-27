from openpyxl import load_workbook
from pathlib import Path
from config import *

COLUMN_MAP = {
    "truck_make": "Truck Interest Make",
    "truck_age": "Truck Interest Age",
    "truck_mileage": "Truck Interest Mileage",
    "truck_hp": "Truck Interest HP",
    "budget": "Budget ($)",
    "finance_cash": "Finance/Cash",
    "trade_in": "Trade-In",
    "preferred_contact": "Preffered Mode of communication",
    "lead_status": "Status",
    "next_action": "Next Action",
    "human_intervention": "Human Intervention",
    "extra_information": "Extra Information",
    "lead_completeness":"Lead Completeness",

    "missing_fields":"Missing Fields",

    "data_quality":"Data Quality"
}


class ExcelWriter:

    def __init__(self):

        self.wb = load_workbook(INPUT_FILE)
        self.ws = self.wb[SHEET_NAME]
        self.output_file = OUTPUT_FILE

        self.headers = {}

        schema_lookup = {name: index + 1 for index, name in enumerate(COLUMN_SCHEMA)}

        for cell in self.ws[HEADER_ROW]:
            if cell.value in schema_lookup:
                self.headers[cell.value] = cell.column

        for name, col in schema_lookup.items():
            self.headers.setdefault(name, col)

    def update_row(self, dataframe_index, data):

        excel_row = HEADER_ROW + 1 + dataframe_index

        for key, value in data.items():

            if key not in COLUMN_MAP:
                continue

            column_name = COLUMN_MAP[key]

            if column_name in self.headers:

                self.ws.cell(
                    row=excel_row,
                    column=self.headers[column_name]
                ).value = value
    def write_duplicate_column(self, df):

        if "Duplicate" not in self.headers:

            duplicate_col = self.ws.max_column + 1

            self.ws.cell(
                row=HEADER_ROW,
                column=duplicate_col
            ).value = "Duplicate"

            self.headers["Duplicate"] = duplicate_col

        col = self.headers["Duplicate"]

        for index, value in enumerate(df["Duplicate"]):

            excel_row = HEADER_ROW + 1 + index

            self.ws.cell(
                row=excel_row,
                column=col
            ).value = value
    def save(self):
        try:

            self.wb.save(self.output_file)

        except PermissionError:

            fallback = Path(self.output_file)

            fallback = fallback.with_name(
                f"{fallback.stem}_updated{fallback.suffix}"
            )

            self.output_file = str(fallback)

            self.wb.save(self.output_file)

        return self.output_file