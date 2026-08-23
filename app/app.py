from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.get("/")
def index():
    return jsonify({"service": "pac-pass-fail-demo"})
