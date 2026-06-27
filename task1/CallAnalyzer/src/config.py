MODEL = "qwen2.5:3b"

INPUT_FILE = "data/input/LeadTracker.xlsx"
OUTPUT_FILE = "data/output/LeadTracker_AI.xlsx"

SHEET_NAME = "Lead Tracker"

HEADER_ROW = 1
TRANSCRIPT_COLUMN = "Notes"

COLUMN_SCHEMA = [
	"Sr. no",
	"Date",
	"Lead source",
	"Customer Name",
	"Blank_1",
	"Email",
	"Location",
	"Hiring Company",
	"Truck Interest Make",
	"Truck Interest Age",
	"Truck Interest Mileage",
	"Truck Interest HP",
	"Truck Interest  Ratio",
	"Weight Capacity",
	"Budget ($)",
	"Finance/Cash",
	"Trade-In",
	"Preffered Mode of communication",
	"Follow-Up Date",
	"Status",
	"Last person connected",
	"Last Contact",
	"Next Action",
	"Notes",
	"Days Since Contact",
	"Blank_2",
	"Blank_3",
	"Blank_4",
	"Blank_5",
	"Blank_6",
	"Blank_7",
	"Blank_8",
	"Blank_9",
	"Blank_10",
	"Blank_11",
]

# Additional columns for AI-assistance
COLUMN_SCHEMA += [
	"Human Intervention",
	"Extra Information",
]