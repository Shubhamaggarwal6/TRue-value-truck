import time
import traceback

from tqdm import tqdm

from analytics import Analytics
from charts import ChartGenerator
from context_builder import ContextBuilder
from crm_preprocessor import CRMPreprocessor
from dashboard import Dashboard
from duplicate_detector import DuplicateDetector
from excel_reader import load_data
from excel_writer import ExcelWriter
from ollama_client import analyze
from parser import parse_json
from pivot_tables import PivotTableGenerator
from quality_checker import QualityChecker
from rule_based_extractor import RuleBasedExtractor
from self_checker import SelfChecker
from standardizer import Standardizer
from text_cleaner import TextCleaner
from validator import Validator
from config import TRANSCRIPT_COLUMN
from feedback_store import build_prompt_examples, append_example

SAVE_EVERY = 10


def merge_missing(base: dict, fallback: dict) -> dict:

    merged = dict(base)

    for field, value in fallback.items():

        if value not in {"", "Unknown", None}:
            merged[field] = value

    return merged

# ---------------------------------------
# Load Prompt
# ---------------------------------------

with open("prompts/extractor.txt", "r", encoding="utf-8") as f:
    prompt = f.read()

# ---------------------------------------
# Load Excel
# ---------------------------------------

df = load_data()

writer = ExcelWriter()

start_time = time.time()

processed = 0
success = 0
failed = 0
skipped = 0

print(f"\nTotal Rows Found : {len(df)}")

# ==========================================================
# PROCESS
# ==========================================================

for index, row in tqdm(
    df.iterrows(),
    total=len(df),
    desc="Processing Leads",
    unit="lead",
    colour="green"
):

    notes = str(row.get(TRANSCRIPT_COLUMN, "")).strip()

    if notes == "" or notes.lower() == "nan":
        skipped += 1
        continue

    status = str(row.get("Status", "")).strip()

    if status != "" and status.lower() != "nan":
        skipped += 1
        continue

    try:

        # ---------------------------------------
        # Preprocess Notes
        # ---------------------------------------

        clean_notes = CRMPreprocessor.preprocess(notes)
        clean_notes = TextCleaner.clean(clean_notes)
        clean_notes = ContextBuilder.build(clean_notes) or clean_notes

        # ---------------------------------------
        # AI Extraction
        # ---------------------------------------

        # Augment prompt with a few recent examples so the model can "learn" from prior corrections
        example_context = build_prompt_examples(limit=5)
        prompt_to_use = (example_context + "\n\n" + prompt) if example_context else prompt

        response = analyze(clean_notes, prompt_to_use)

        data = parse_json(response)

        rule_data = RuleBasedExtractor.extract(notes)

        # Merge deterministic rule-based values into model output when missing
        original_data = dict(data)
        data = merge_missing(data, rule_data)

        # ---------------------------------------
        # Self Checker
        # ---------------------------------------

        if SelfChecker.needs_review(data):

            print("🔍 Self Checking...")

            try:
                data = SelfChecker.verify(
                    clean_notes,
                    data
                )
            except KeyboardInterrupt:
                tqdm.write("⚠ Self-check interrupted; continuing with current extraction")
            except Exception as e:
                tqdm.write(f"⚠ Self-check failed ({e}); continuing with current extraction")

            data = merge_missing(data, rule_data)

        # If rule_data corrected any field compared to original LLM parse, log as feedback
        corrections = {}
        for k, v in data.items():
            orig_v = original_data.get(k)
            if orig_v in {None, "", "Unknown"} and v not in {None, "", "Unknown"}:
                corrections[k] = v

        if corrections:
            try:
                append_example(notes, data, source="rule_merge")
            except Exception:
                pass

        # ---------------------------------------
        # Standardize
        # ---------------------------------------

        data = Standardizer.standardize(data)

        # ---------------------------------------
        # Validate
        # ---------------------------------------

        data = Validator.validate(data)

        # If user used qualifier words like 'under', 'more', 'between' near numbers, mark for review
        qualifier_words = ["under", "more", "between", "below", "max", "maximum"]
        notes_l = notes.lower()
        if any(w in notes_l for w in qualifier_words):
            data.setdefault("extra_information", "")
            appended = data["extra_information"] or ""
            if "Qualifier words present" not in appended:
                appended = (appended + "; " if appended else "") + "Qualifier words present"
            data["extra_information"] = appended

        # If all main extraction fields are Unknown, force human intervention = High
        key_fields = [
            "truck_make", "truck_age", "truck_mileage", "budget", "next_action"
        ]

        all_unknown = True
        for k in key_fields:
            v = data.get(k, None)
            if v not in (None, "", "Unknown"):
                all_unknown = False
                break

        if all_unknown:
            data["human_intervention"] = "High"
            data.setdefault("extra_information", "")
            if "All fields unknown" not in data["extra_information"]:
                data["extra_information"] = (data["extra_information"] + "; " if data["extra_information"] else "") + "All fields unknown - manual review required"

        # ---------------------------------------
        # Quality
        # ---------------------------------------

        quality = QualityChecker.analyze(data)

        data.update(quality)

        # ---------------------------------------
        # Update Excel
        # ---------------------------------------

        writer.update_row(index, data)

        # If human intervention was flagged High, persist example for future prompts
        try:
            if data.get("human_intervention") == "High":
                append_example(notes, data, source="human_intervention")
        except Exception:
            pass

        processed += 1
        success += 1

        if processed % SAVE_EVERY == 0:

            writer.save()

            tqdm.write(f"💾 Saved after {processed} rows")

    except Exception:

        failed += 1

        tqdm.write(f"\n❌ Error in Row {index+1}")

        traceback.print_exc()

# ==========================================================
# SAVE FINAL FILE
# ==========================================================

excel_file = writer.save()

# ==========================================================
# DUPLICATE DETECTION
# ==========================================================

print("\nChecking duplicates...")

df = DuplicateDetector.detect(df)

writer.save()

# ==========================================================
# ANALYTICS
# ==========================================================

analytics = Analytics.calculate(df)

# ==========================================================
# CREATE PIVOTS
# ==========================================================

try:

    pivot = PivotTableGenerator(excel_file)

    pivot.create()

except Exception as e:

    print("\n⚠ Pivot Table Error")

    print(e)

# ==========================================================
# CREATE CHARTS
# ==========================================================

try:

    charts = ChartGenerator(excel_file)

    charts.create()

except Exception as e:

    print("\n⚠ Chart Error")

    print(e)

# ==========================================================
# DASHBOARD
# ==========================================================

try:

    Dashboard.create(
        excel_file,
        analytics
    )

except Exception as e:

    print("\n⚠ Dashboard Error")

    print(e)

# ==========================================================
# SUMMARY
# ==========================================================

print("\n" + "=" * 60)

print("PROCESS COMPLETED")

print("=" * 60)

print(f"Processed : {processed}")

print(f"Success   : {success}")

print(f"Failed    : {failed}")

print(f"Skipped   : {skipped}")

print(f"Time      : {time.time()-start_time:.2f} sec")