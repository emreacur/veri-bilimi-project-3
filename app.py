from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify({"project": "veri bilimi Project 3", "description": "veri bilimi otomatik proje #3 - hızlı prototip ve örnek uygulama.", "status": "ready"})

@app.get("/health")
def health():
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
