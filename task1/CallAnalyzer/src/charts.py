import os
import win32com.client as win32


class ChartGenerator:

    def __init__(self, excel_file):

        self.file = os.path.abspath(excel_file)

    def create(self):

        excel = win32.Dispatch("Excel.Application")

        excel.Visible = False
        excel.DisplayAlerts = False

        wb = excel.Workbooks.Open(self.file)

        pivot_sheet = wb.Worksheets("Pivot Tables")

        try:
            wb.Worksheets("Dashboard").Delete()
        except:
            pass

        dashboard = wb.Worksheets.Add()
        dashboard.Name = "Dashboard"

        dashboard.Range("A1").Value = "AI SALES DASHBOARD"

        charts = dashboard.ChartObjects()

        # ------------------------------------
        # Chart 1
        # ------------------------------------

        chart = charts.Add(20, 50, 350, 220)

        chart.Chart.SetSourceData(
            pivot_sheet.Range("B2:C6")
        )

        chart.Chart.ChartType = 5

        chart.Chart.HasTitle = True

        chart.Chart.ChartTitle.Text = "Lead Status"

        # ------------------------------------
        # Chart 2
        # ------------------------------------

        chart = charts.Add(420, 50, 350, 220)

        chart.Chart.SetSourceData(
            pivot_sheet.Range("H2:I10")
        )

        chart.Chart.ChartType = 51

        chart.Chart.HasTitle = True

        chart.Chart.ChartTitle.Text = "Truck Demand"

        # ------------------------------------
        # Chart 3
        # ------------------------------------

        chart = charts.Add(20, 320, 350, 220)

        chart.Chart.SetSourceData(
            pivot_sheet.Range("B20:C24")
        )

        chart.Chart.ChartType = 5

        chart.Chart.HasTitle = True

        chart.Chart.ChartTitle.Text = "Finance vs Cash"

        # ------------------------------------
        # Chart 4
        # ------------------------------------

        chart = charts.Add(420, 320, 350, 220)

        chart.Chart.SetSourceData(
            pivot_sheet.Range("H20:I30")
        )

        chart.Chart.ChartType = 51

        chart.Chart.HasTitle = True

        chart.Chart.ChartTitle.Text = "Lead Source"

        # ------------------------------------
        # Chart 5
        # ------------------------------------

        chart = charts.Add(20, 590, 350, 220)

        chart.Chart.SetSourceData(
            pivot_sheet.Range("B38:C45")
        )

        chart.Chart.ChartType = 51

        chart.Chart.HasTitle = True

        chart.Chart.ChartTitle.Text = "Preferred Contact"

        # ------------------------------------
        # Chart 6
        # ------------------------------------

        chart = charts.Add(420, 590, 350, 220)

        chart.Chart.SetSourceData(
            pivot_sheet.Range("H38:I50")
        )

        chart.Chart.ChartType = 51

        chart.Chart.HasTitle = True

        chart.Chart.ChartTitle.Text = "Top Locations"

        wb.Save()

        wb.Close()

        excel.Quit()

        print("✅ Dashboard Created")