import pytesseract
import cv2
from matplotlib import pyplot as plt


def extract_ocr_data(img, debug=False):
    """Run OCR and return all text elements with bounding boxes."""
    pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"
    ocr_data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    if debug:
        # Draw bounding boxes on a copy of the image to visualize what OCR sees
        img_rgb = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        for i, text in enumerate(ocr_data["text"]):
            if text.strip():
                x, y, w, h = (ocr_data["left"][i],
                              ocr_data["top"][i],
                              ocr_data["width"][i],
                              ocr_data["height"][i])
                cv2.rectangle(img_rgb, (x, y), (x + w, y + h), (0, 255, 0), 1)
                cv2.putText(img_rgb, text, (x, y - 5),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 0, 0), 1)
        plt.figure(figsize=(12, 12))
        plt.imshow(cv2.cvtColor(img_rgb, cv2.COLOR_BGR2RGB))
        plt.title("OCR Detected Words and Boxes")
        plt.savefig("data/debug/4ocr_engine_steps.png")

    print(f"[INFO] Extracted {len([t for t in ocr_data['text'] if t.strip()])} text items.\n{ocr_data["text"]}")

    return ocr_data
