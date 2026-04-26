# 🧠 DDR AI System (AI/ML Assignment)

## 📌 Overview
This project is an AI-based system that converts unstructured inspection PDF documents into structured Detailed Diagnostic Reports (DDR). It extracts data, processes it using rule-based AI logic, and generates a final structured report.

---

## ⚙️ Workflow
PDF → Text & Image Extraction → AI Processing → Structured DDR Report Generation

---

## 🧩 Modules

### 1. Extractor Module (extractor.py)
- Extracts text and images from PDF files
- Stores extracted images in local folder

---

### 2. AI Processor Module (ai_processor.py)
- Analyzes extracted text
- Detects issues like cracks, leakage, and temperature variations
- Generates:
  - Observations
  - Severity level
  - Root cause analysis

---

### 3. Report Generator Module (report_generator.py)
- Converts processed data into a structured DDR report
- Organizes output into clean sections
- Includes extracted images

---

## 🛠️ Tech Stack
- Python
- PyMuPDF (fitz)
- OS module

---

## 📂 Project Structure
DDR_AI_System/
├── app.py
├── extractor.py
├── ai_processor.py
├── report_generator.py
├── test_extractor.py
├── test_processor.py
├── sample.pdf
├── DDR_Report.txt
└── output_images/

---

## ▶️ How to Run
Run the main file:
```bash id="run_simple"
python app.py
