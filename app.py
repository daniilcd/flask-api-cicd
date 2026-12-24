from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(service="devops-lab", version="1.0.1")


@app.get("/health")
def health():
    return jsonify(status="ok")
