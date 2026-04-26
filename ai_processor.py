# ---------------------------------------------
# AI PROCESSOR MODULE
# Purpose:
# Convert extracted PDF text into structured DDR insights
# ---------------------------------------------

def process_text_data(text):
    """
    This function processes raw extracted text from PDF
    and converts it into structured information for DDR report.
    """

    # Safety check: if text is empty or None
    if not text:
        text = ""

    # Convert text to lowercase for easy keyword matching
    text_lower = text.lower()

    # -------------------------------
    # 1. PROPERTY SUMMARY
    # -------------------------------
    summary = (
        "Inspection completed. Data has been analyzed and structured for DDR report generation."
    )

    # -------------------------------
    # 2. AREA-WISE OBSERVATIONS
    # -------------------------------
    observations = []

    # Detect issues using keywords
    if "crack" in text_lower:
        observations.append("Structural cracks detected in the inspected area.")

    if "leak" in text_lower:
        observations.append("Water leakage observed in certain sections.")

    if "temperature" in text_lower:
        observations.append("Thermal variations observed in inspection data.")

    # If no issues found
    if len(observations) == 0:
        observations.append(
            "No explicit defects detected in the provided data. "
            "However, data may be incomplete or unstructured."
        )

    # -------------------------------
    # 3. ROOT CAUSE ANALYSIS
    # -------------------------------
    root_cause = (
        "Possible causes include environmental stress, aging materials, "
        "moisture ingress, or structural wear and tear."
    )

    # -------------------------------
    # 4. SEVERITY ASSESSMENT
    # -------------------------------

    # Default values
    severity = "Low"
    severity_reason = "No major risk indicators detected in available data."

    # Higher priority conditions
    if "crack" in text_lower:
        severity = "High"
        severity_reason = "Cracks may indicate structural instability and require immediate attention."

    elif "leak" in text_lower:
        severity = "Medium"
        severity_reason = "Leakage may lead to long-term structural damage if not addressed."

    elif "temperature" in text_lower:
        severity = "Low-Medium"
        severity_reason = "Thermal variations observed but no immediate structural failure detected."

    # -------------------------------
    # 5. RECOMMENDATIONS
    # -------------------------------
    recommendations = [
        "Conduct detailed structural inspection.",
        "Repair leakage points immediately if found.",
        "Monitor affected areas regularly.",
        "Perform periodic maintenance checks."
    ]

    # -------------------------------
    # 6. ADDITIONAL NOTES
    # -------------------------------
    notes = (
        "This report is generated using rule-based AI processing. "
        "Results depend on input quality and completeness of inspection data."
    )

    # -------------------------------
    # 7. MISSING INFORMATION
    # -------------------------------
    missing_info = (
        "Detailed area-wise mapping, exact measurements, and structured annotations "
        "were not available in the input data."
    )

    # -------------------------------
    # FINAL STRUCTURED OUTPUT
    # -------------------------------
    return {
        "summary": summary,
        "observations": observations,
        "root_cause": root_cause,
        "severity": severity,
        "severity_reason": severity_reason,
        "recommendations": recommendations,
        "notes": notes,
        "missing_info": missing_info
    }


# ---------------------------------------------
# TEST BLOCK (run only this file directly)
# ---------------------------------------------
if __name__ == "__main__":
    sample_text = "crack leak temperature"
    result = process_text_data(sample_text)

    print("\nTEST OUTPUT:")
    print(result)