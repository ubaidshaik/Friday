# telugu_crops.py
CROP_MAP = {
    "Paddy": "బియ్యం",
    "Groundnut": "నూనెగింజ",
    "Tomato": "టమాటా",
    "Chilli": "మిరప",
    "Cotton": "పత్తి",
    "Maize": "మొక్కజొన్న"
}

def get_telugu_crop(crop):
    return CROP_MAP.get(crop, crop)

def get_english_crop(telugu_crop):
    reverse_map = {v: k for k, v in CROP_MAP.items()}
    return reverse_map.get(telugu_crop, telugu_crop)