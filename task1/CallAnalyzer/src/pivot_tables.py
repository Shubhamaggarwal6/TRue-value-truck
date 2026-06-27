import os
import win32com.client as win32


class PivotTableGenerator:

    def __init__(self, excel_file):

        self.excel_file = os.path.abspath(excel_file)

    def create(self):

        excel = win32.Dispatch("Excel.Application")

        excel.Visible = False

        excel.DisplayAlerts = False

        wb = excel.Workbooks.Open(self.excel_file)

        source_sheet = wb.Worksheets("Lead Tracker")

        # -----------------------------------------
        # Delete old Pivot sheet
        # -----------------------------------------
        try:
            wb.Worksheets("Pivot Tables").Delete()
        except:
            pass

        pivot_sheet = wb.Worksheets.Add()

        pivot_sheet.Name = "Pivot Tables"

        last_row = source_sheet.Cells(
            source_sheet.Rows.Count,
            1
        ).End(-4162).Row

        last_col = source_sheet.Cells(
            3,
            source_sheet.Columns.Count
        ).End(-4159).Column

        source_data = source_sheet.Range(
            source_sheet.Cells(3, 1),
            source_sheet.Cells(last_row, last_col)
        )

        cache = wb.PivotCaches().Create(
            SourceType=1,
            SourceData=source_data
        )

        # ====================================================
        # Pivot 1 : Lead Status
        # ====================================================

        table1 = cache.CreatePivotTable(
            TableDestination=pivot_sheet.Cells(2, 2),
            TableName="PivotStatus"
        )

        table1.PivotFields("Status").Orientation = 1

        table1.AddDataField(
            table1.PivotFields("Status"),
            "Count",
            -4112
        )

        # ====================================================
        # Pivot 2 : Truck Make
        # ====================================================

        table2 = cache.CreatePivotTable(
            TableDestination=pivot_sheet.Cells(2, 8),
            TableName="PivotTruck"
        )

        table2.PivotFields("Truck Interest Make").Orientation = 1

        table2.AddDataField(
            table2.PivotFields("Truck Interest Make"),
            "Count",
            -4112
        )

        # ====================================================
        # Pivot 3 : Finance
        # ====================================================

        table3 = cache.CreatePivotTable(
            TableDestination=pivot_sheet.Cells(20, 2),
            TableName="PivotFinance"
        )

        table3.PivotFields("Finance/Cash").Orientation = 1

        table3.AddDataField(
            table3.PivotFields("Finance/Cash"),
            "Count",
            -4112
        )

        # ====================================================
        # Pivot 4 : Lead Source
        # ====================================================

        table4 = cache.CreatePivotTable(
            TableDestination=pivot_sheet.Cells(20, 8),
            TableName="PivotLeadSource"
        )

        table4.PivotFields("Lead source").Orientation = 1

        table4.AddDataField(
            table4.PivotFields("Lead source"),
            "Count",
            -4112
        )

        # ====================================================
        # Pivot 5 : Preferred Contact
        # ====================================================

        table5 = cache.CreatePivotTable(
            TableDestination=pivot_sheet.Cells(38, 2),
            TableName="PivotContact"
        )

        table5.PivotFields(
            "Preffered Mode of communication"
        ).Orientation = 1

        table5.AddDataField(
            table5.PivotFields(
                "Preffered Mode of communication"
            ),
            "Count",
            -4112
        )

        # ====================================================
        # Pivot 6 : Location
        # ====================================================

        table6 = cache.CreatePivotTable(
            TableDestination=pivot_sheet.Cells(38, 8),
            TableName="PivotLocation"
        )

        table6.PivotFields("Location").Orientation = 1

        table6.AddDataField(
            table6.PivotFields("Location"),
            "Count",
            -4112
        )

        wb.Save()

        wb.Close()

        excel.Quit()

        print("✅ Pivot Tables Created")