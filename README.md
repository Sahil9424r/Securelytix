# Securelytix 🛡️

**Securelytix** is an automated pipeline designed to detect and redact Personally Identifiable Information (PII) from handwritten medical progress reports and documents.

By leveraging Computer Vision and Transformer-based OCR, this tool identifies sensitive data (such as Patient Names, IDs, and Phone Numbers) and securely redacts it to ensure patient privacy and HIPAA/GDPR compliance.

## 🚀 Features

* **Line-Level Detection**: Uses **Tesseract** to intelligently detect and segment lines of text from full-page documents.
* **Handwritten OCR**: Utilizes Microsoft's **TrOCR** (`microsoft/trocr-base-handwritten`) for high-accuracy recognition of handwritten medical notes.
* **PII Extraction**: Regex-based engine to identify:
    * Patient Names (Capitalized sequences)
    * Medical/Hospital IDs (Numeric patterns)
    * Phone Numbers
* **Auto-Redaction**: Maps detected PII back to the original image coordinates and applies a black mask.
* **Modular Design**: extensible support for other OCR engines (Gemini, HuggingFace, EasyOCR).

## 📂 Project Structure

```text
securelytix/
├── data/
│   ├── raw/                 # Input images (medical records)
│   └── output/              # Redacted results
├── src/
│   ├── detect.py            # Line detection & image resizing using Tesseract
│   ├── ocr.py               # TrOCR implementation (VisionEncoderDecoderModel)
│   ├── pii_extraction.py    # Regex logic for identifying sensitive data
│   ├── preprocessing.py     # Basic image processing (grayscale, etc.)
│   ├── redact.py            # Coordinate mapping and visual redaction
│   ├── text_cleaning.py     # Text normalization utils
│   ├── ocr_gemini.py        # (Optional) OCR module using Google Gemini
│   └── ocr_hf.py            # (Optional) OCR module using Hugging Face API
├── main.py                  # Entry point: runs the full pipeline
├── requirements.txt         # Python dependencies
└── README.md
