
from openpyxl import load_workbook


class Dashboard:

    @staticmethod
    def create(file_name, analytics):

        wb = load_workbook(file_name)

        if "Dashboard" in wb.sheetnames:
            del wb["Dashboard"]

        ws = wb.create_sheet("Dashboard")

        ws["A1"] = "TRUCK SALES DASHBOARD"

        row = 3

        for key, value in analytics.items():

            ws.cell(row=row, column=1).value = key

            ws.cell(row=row, column=2).value = value

            row += 1

        wb.save(file_name)