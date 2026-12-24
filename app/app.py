import os
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def index():
    return "SecureShip API", 200


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    expected = os.environ.get("ADMIN_PASSWORD")
    if expected and data.get("user") == "admin" and data.get("password") == expected:
        return jsonify(message="welcome"), 200
    return jsonify(error="invalid credentials"), 401
