
import requests, json
from config import AZURE_VISION_KEY, AZURE_VISION_ENDPOINT

def read_text(image_bytes):
    url = AZURE_VISION_ENDPOINT + "/vision/v3.2/ocr"
    headers = {
        "Ocp-Apim-Subscription-Key": AZURE_VISION_KEY,
        "Content-Type": "application/octet-stream"
    }
    r = requests.post(url, headers=headers, data=image_bytes)
    result = r.json()
    words = []
    for region in result.get("regions", []):
        for line in region.get("lines", []):
            for w in line.get("words", []):
                words.append(w["text"])
    return " ".join(words)
