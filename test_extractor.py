# ---------------------------------------------
# DEBUG TEST FILE
# ---------------------------------------------

print("STEP 1: File started")   # This MUST print

from extractor import extract_pdf_data

print("STEP 2: Import successful")  # This MUST print

pdf_path = "sample.pdf"
output_folder = "output_images"

print("STEP 3: Before function call")

data = extract_pdf_data(pdf_path, output_folder)

print("STEP 4: After function call")

print("\nTEXT PREVIEW:\n")
print(data["text"][:300])

print("\nIMAGES:\n")
print(data["images"])