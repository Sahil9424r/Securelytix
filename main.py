from src.detect import load_and_resize, get_line_boxes, crop_box
from src.ocr import trocr_ocr
from src.text_cleaning import clean_text
from src.pii_extraction import extract_pii
from src.redact import redact
import os
import cv2

IMAGE = "data/raw/page_30.jpg"

def pipeline(path):
    print("\n🔧 Loading image...")
    img = load_and_resize(path)

    print("\n📐 Detecting lines with Tesseract...")
    line_boxes = get_line_boxes(img)

    if not line_boxes:
        print("⚠ No lines detected. Running OCR on entire image instead.")
        full_text = trocr_ocr(path)
        cleaned = clean_text(full_text)
        print("\n📝 Extracted Text:\n", cleaned[:500], "...")
        
        pii = extract_pii(cleaned)
        print("\n🔍 PII Detected:\n", pii)
        return

    all_lines = []

    print(f"\n🧠 Running TrOCR on {len(line_boxes)} detected lines...")
    for box in line_boxes:
        crop = crop_box(img, box)
        _, buf = cv2.imencode(".jpg", crop)

        # Save temporary cropped line
        temp_path = "temp_line.jpg"
        with open(temp_path, "wb") as f:
            f.write(buf.tobytes())

        text = trocr_ocr(temp_path)
        all_lines.append(text)

    # Join all extracted lines
    full_text = "\n".join(all_lines)
    cleaned = clean_text(full_text)

    print("\n📝 Extracted Text (preview):\n", cleaned[:500], "...\n")

    # Extract PII
    pii = extract_pii(cleaned)
    print("\n🔍 PII Detected:\n", pii)

    # Prepare output folder
    os.makedirs("data/output", exist_ok=True)

    # APPLY SAFE REDACTION (no more KeyError!)
    redact(
        path,
        "data/output/redacted.jpg",
        pii.get("names", []) +
        pii.get("ids", []) +
        pii.get("phones", [])
    )

    print("\n✅ Redacted image saved: data/output/redacted.jpg")


# Run pipeline
pipeline(IMAGE)