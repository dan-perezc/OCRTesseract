import re

KNOWN_LABELS = {
    "employee_ssn": ["employee's soc. sec. no."],
    "wages": ["wages, tips, other comp"],
    "federal_income_tax_withheld": ["federal income tax withheld"],
    "social_security_wages": ["social security wages"],
    "social_security_tax_withheld": ["social security tax withheld"],
    "medicare_wages": ["medicare wages and tips"],
    "medicare_tax_withheld": ["medicare tax withheld"],
    "employer_ein": ["employer id number (ein)"],
    "employer_name": ["employer's name"],
    "employer_address": ["street", "city", "zip"],
    "state_wages": ["state wages"],
    "state_income_tax": ["state income tax"],
}


def extract_w2_data_by_word(ocr_dict):
    print("[INFO] Parsing OCR output for known W-2 fields ...")
    data = {}
    n = len(ocr_dict["text"])

    for i in range(n):
        text = ocr_dict["text"][i].strip().lower()
        if not text:
            continue

        for key, labels in KNOWN_LABELS.items():
            if any(lbl in text for lbl in labels):
                x, y = ocr_dict["left"][i], ocr_dict["top"][i]
                value = find_nearest_value(ocr_dict, x, y)
                data[key] = value
    return data


def extract_w2_data(ocr_dict):
    print("[INFO] Parsing OCR output for known W-2 fields ...")
    data = {}

    merged_lines = join_until_box_marker(ocr_dict)

    for i, text in enumerate(merged_lines):
        for key, labels in KNOWN_LABELS.items():
            if any(lbl in text for lbl in labels):
                # get coordinates of first occurrence in OCR for proximity lookup
                idx = next((j for j, t in enumerate(ocr_dict["text"]) if t.lower() in text), 0)
                x, y = ocr_dict["left"][idx], ocr_dict["top"][idx]
                value = find_nearest_value(ocr_dict, x, y)
                data[key] = value
    return data


def join_until_box_marker(ocr_dict):
    """
    Joins consecutive OCR tokens into phrases,
    stopping when a box marker (1–20, a–d, 12a–12d, etc.) appears.
    """
    tokens = [t.strip() for t in ocr_dict["text"] if t.strip()]
    joined_lines = []
    current_phrase = []

    # regex for W-2 style markers: 1–20, 12a–12d, a–d, etc.
    box_pattern = re.compile(r"^(\d+|1[0-9]|20|[a-e]|1[0-9][a-d])$", re.IGNORECASE)

    for token in tokens:
        if box_pattern.match(token.lower()):
            # flush the current phrase before marker
            if current_phrase:
                joined_lines.append(" ".join(current_phrase).lower())
                current_phrase = []
            joined_lines.append(token.lower())  # keep the marker itself
        else:
            current_phrase.append(token)

    if current_phrase:
        joined_lines.append(" ".join(current_phrase).lower())
    print(joined_lines)
    return joined_lines


def find_nearest_value(ocr_dict, x, y, vertical_thresh=70, horizontal_thresh=140):
    """Find the closest numeric text to the given coordinates."""
    best_val = None
    best_dist = 1e9
    for i, txt in enumerate(ocr_dict["text"]):
        t = txt.strip()
        if not re.match(r"^[\$]?\d+[.,]?\d*$", t):
            continue
        dx = ocr_dict["left"][i] - x
        dy = ocr_dict["top"][i] - y
        if 0 <= dy < vertical_thresh or 0 <= dx < horizontal_thresh:
            dist = (dx**2 + dy**2)**0.5
            if dist < best_dist:
                best_val = t
                best_dist = dist
    return best_val
