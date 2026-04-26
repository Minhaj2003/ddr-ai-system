# ---------------------------------------------
# EXTRACTOR MODULE
# Purpose:
# Extract text and images from a PDF file
# ---------------------------------------------

import fitz  # PyMuPDF library for handling PDFs
import os    # Used for file and folder operations


def extract_pdf_data(pdf_path, output_folder):
    """
    Function to extract text and images from a PDF

    Parameters:
    pdf_path (str): Path of the PDF file
    output_folder (str): Folder where extracted images will be stored

    Returns:
    dict: Contains extracted text and image paths
    """

    # Open the PDF document
    doc = fitz.open(pdf_path)

    # List to store all extracted text
    all_text = []

    # List to store paths of extracted images
    image_paths = []

    # If output folder does not exist, create it
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Loop through each page of the PDF
    for page_number, page in enumerate(doc):

        # -------- TEXT EXTRACTION --------

        # Extract text from the current page
        text = page.get_text()

        # Add extracted text to list
        all_text.append(text)


        # -------- IMAGE EXTRACTION --------

        # Get all images from the current page
        images = page.get_images(full=True)

        # Loop through each image
        for img_index, img in enumerate(images):

            # Get image reference
            xref = img[0]

            # Extract image data using reference
            base_image = doc.extract_image(xref)

            # Get image bytes
            image_bytes = base_image["image"]

            # Create a filename for the image
            image_filename = f"{output_folder}/page{page_number+1}_img{img_index+1}.png"

            # Save image to disk
            with open(image_filename, "wb") as f:
                f.write(image_bytes)

            # Store the image path
            image_paths.append(image_filename)

    # Combine all text into a single string
    final_text = "\n".join(all_text)

    # Return extracted data
    return {
        "text": final_text,
        "images": image_paths
    }