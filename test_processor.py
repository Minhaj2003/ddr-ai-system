# ---------------------------------------------
# DEBUG TEST AI PROCESSOR
# ---------------------------------------------

print("STEP 1: File started")

from extractor import extract_pdf_data
print("STEP 2: Extractor imported")

from ai_processor import process_text_data
print("STEP 3: Processor imported")

# Step 1: Extract data
print("STEP 4: Before extraction")
data = extract_pdf_data("sample.pdf", "output_images")
print("STEP 5: After extraction")

# Step 2: Process data
print("STEP 6: Before processing")
processed = process_text_data(data["text"])
print("STEP 7: After processing")

# Step 3: Print results
print("\nPROCESSED DATA:\n")

for key, value in processed.items():
    print(f"{key}: {value}")