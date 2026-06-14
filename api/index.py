from flask import Flask, jsonify, send_from_directory
import requests, os

app = Flask(__name__, static_folder=None)

# Read DeepSeek API Key from environment variable (set in Vercel)
api_key = os.environ.get("DEEPSEEK_API_KEY", "")

@app.route("/api/balance")
def get_balance():
    if not api_key:
        return jsonify({"error": "API Key not configured"}), 500
    try:
        r = requests.get(
            "https://api.deepseek.com/user/balance",
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=15
        )
        if r.status_code == 200:
            d = r.json()
            bi = d["balance_infos"][0]
            return jsonify({
                "total_balance": bi["total_balance"],
                "granted_balance": bi["granted_balance"],
                "topped_up_balance": bi["topped_up_balance"],
                "is_available": d["is_available"],
                "currency": bi["currency"]
            })
        return jsonify({"error": f"API error: {r.status_code}"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/")
def index():
    return send_from_directory(".", "index.html")
