import json
import cv2
from src.preprocess import preprocess_image, preprocess_image_simple
from src.ocr_engine import extract_ocr_data
from src.parser import extract_w2_data

if __name__ == "__main__":
    image_path = "data/samples/sample_W2.png"
    # image_path = "data/samples/sample_W3.png"
    img = preprocess_image_simple(image_path, debug=True)
    ocr_data = extract_ocr_data(img, debug=True)
    parsed = extract_w2_data(ocr_data)
    # Save JSON output
    output_path = "data/output/w2_result.json"
    with open(output_path, "w") as f:
        json.dump(parsed, f, indent=2)

    print(f"✅ W-2 data saved to {output_path}")
