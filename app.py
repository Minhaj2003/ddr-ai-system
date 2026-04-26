# ---------------------------------------------
# MAIN APPLICATION
# Purpose:
# Run full pipeline: Extract → Process → Generate Report
# ---------------------------------------------

from extractor import extract_pdf_data
from ai_processor import process_text_data
from report_generator import generate_report

# Step 1: Extract data
data = extract_pdf_data("sample.pdf", "output_images")

# Step 2: Process text
processed = process_text_data(data["text"])

# Step 3: Generate report
generate_report(processed, data["images"])