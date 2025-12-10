# src/detect.py
import cv2
import pytesseract

# If needed specify path:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def load_and_resize(path, max_side=1800):
    img = cv2.imread(path)
    if img is None:
        raise FileNotFoundError(path)

    h, w = img.shape[:2]
    if max(h, w) > max_side:
        scale = max_side / max(h, w)
        img = cv2.resize(img, (int(w*scale), int(h*scale)))
    return img

def get_line_boxes(img):
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    lines = {}
    for i in range(len(data["text"])):
        if data["text"][i].strip() == "":
            continue

        key = (
            data["block_num"][i],
            data["par_num"][i],
            data["line_num"][i]
        )

        x, y, w, h = data["left"][i], data["top"][i], data["width"][i], data["height"][i]

        if key not in lines:
            lines[key] = {"minx": x, "miny": y, "maxx": x+w, "maxy": y+h}
        else:
            lines[key]["minx"] = min(lines[key]["minx"], x)
            lines[key]["miny"] = min(lines[key]["miny"], y)
            lines[key]["maxx"] = max(lines[key]["maxx"], x+w)
            lines[key]["maxy"] = max(lines[key]["maxy"], y+h)

    result = []
    for key, ln in lines.items():
        box = (ln["minx"], ln["miny"], ln["maxx"] - ln["minx"], ln["maxy"] - ln["miny"])
        result.append(box)

    result.sort(key=lambda b: b[1])  # sort by top (y)
    return result

def crop_box(img, box, pad=5):
    x, y, w, h = box
    return img[max(0, y-pad):y+h+pad, max(0, x-pad):x+w+pad]
