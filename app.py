
from flask import Flask, request, jsonify
import os
import hmac

app = Flask(__name__)

@app.route("/")
def home():
    return "MAN TOOL SERVER ONLINE"

@app.route("/verify", methods=["POST"])
def verify():
    data = request.get_json(silent=True) or {}
    user_key = str(data.get("key", ""))

    valid_keys = os.getenv("MAN_KEYS", "").split(",")

    for key in valid_keys:
        key = key.strip()
        if key and hmac.compare_digest(user_key, key):
            return jsonify({
                "status": "success",
                "message": "MAN TOOL ACCESS GRANTED"
            })

    return jsonify({
        "status": "failed",
        "message": "INVALID KEY"
    }), 403
