import cv2
import pytesseract

def redact(input_path, output_path, pii_list):
    img = cv2.imread(input_path)
    if img is None:
        print("ERROR: Unable to load image.")
        return

    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    for i, word in enumerate(data["text"]):
        for pii in pii_list:
            if pii.lower() in word.lower():
                x, y, w, h = data["left"][i], data["top"][i], data["width"][i], data["height"][i]
                cv2.rectangle(img, (x, y), (x + w, y + h), (0,0,0), -1)

    cv2.imwrite(output_path, img)
