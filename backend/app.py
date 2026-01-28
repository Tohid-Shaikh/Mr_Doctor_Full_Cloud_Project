
from flask import Flask, render_template, request, jsonify, send_file
import io

from services.tts_service import speak
from services.vision_service import read_text
from services.firebase_service import log_search
from services.mysql_service import find_medicine

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    name = request.form.get("medicine").lower()
    info = find_medicine(name)
    if not info:
        info = "Medicine not found in database."
    log_search({"medicine": name, "result": info})
    return jsonify({"info": info})

@app.route("/speak", methods=["POST"])
def tts():
    text = request.json.get("text")
    audio = speak(text)
    return send_file(io.BytesIO(audio), mimetype="audio/mpeg")

@app.route("/upload", methods=["POST"])
def upload():
    img = request.files["image"].read()
    text = read_text(img)
    return jsonify({"detected_text": text})

@app.route("/health", methods=["POST"])
def health():
    s = request.form.get("symptom").lower()
    if "fever" in s:
        return jsonify({"reply": "Drink fluids and take paracetamol."})
    elif "pain" in s:
        return jsonify({"reply": "Use mild painkiller and rest."})
    else:
        return jsonify({"reply": "Consult doctor for proper diagnosis."})

if __name__ == "__main__":
    app.run(debug=True)
