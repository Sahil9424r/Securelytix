from transformers import TrOCRProcessor, VisionEncoderDecoderModel
from PIL import Image
import torch

print("Loading Small TrOCR model (microsoft/trocr-base-handwritten)...")

processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-handwritten")
model = VisionEncoderDecoderModel.from_pretrained("microsoft/trocr-base-handwritten")

def trocr_ocr(img_path):
    image = Image.open(img_path).convert("RGB")

    pixel_values = processor(image, return_tensors="pt").pixel_values

    generated_ids = model.generate(pixel_values, max_length=256)

    text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]

    return text