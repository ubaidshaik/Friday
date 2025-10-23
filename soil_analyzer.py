import re
import pytesseract
from PIL import Image
import pdfplumber

def extract_soil_data(text):
    ph = re.search(r'pH[:\s]*([\d.]+)', text, re.IGNORECASE)
    n = re.search(r'Nitrogen[:\s]*([\d.]+)', text, re.IGNORECASE)
    p = re.search(r'Phosphorus[:\s]*([\d.]+)', text, re.IGNORECASE)
    k = re.search(r'Potassium[:\s]*([\d.]+)', text, re.IGNORECASE)
    return {
        "pH": float(ph.group(1)) if ph else 6.5,
        "Nitrogen": float(n.group(1)) if n else 280,
        "Phosphorus": float(p.group(1)) if p else 15,
        "Potassium": float(k.group(1)) if k else 200
    }

def read_soil_report(file_path):
    text = ""
    ext = file_path.split('.')[-1].lower()
    if ext in ["jpg", "jpeg", "png"]:
        img = Image.open(file_path)
        text = pytesseract.image_to_string(img)
    elif ext == "pdf":
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
    else:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
    return extract_soil_data(text)

def recommend_crop_from_soil(soil_data, district="East Godavari"):
    ph = soil_data["pH"]
    if 5.5 <= ph <= 7.0:
        return "Paddy"
    elif ph > 7.5:
        return "Cotton"
    elif ph < 6.0:
        return "Groundnut"
    else:
        return "Tomato"