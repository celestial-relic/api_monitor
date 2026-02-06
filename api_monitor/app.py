from flask import Flask, request, jsonify, send_from_directory
import requests
import time

app = Flask(__name__)

# In-memory log storage (simple + fast for demo)
logs = []


# --------------------
# Web Demo
# --------------------
@app.route("/")
def index():
    return send_from_directory(".", "index.html")


# --------------------
# Monitor API
# --------------------
@app.route("/monitor", methods=["POST"])
def monitor():
    data = request.get_json()
    url = data.get("url")

    if not url:
        return jsonify({"msg": "API URL is required"}), 400

    start_time = time.time()

    try:
        response = requests.get(url, timeout=10)
        response_time = round((time.time() - start_time) * 1000, 2)

        log = {
            "url": url,
            "status_code": response.status_code,
            "response_time_ms": response_time
        }

        logs.append(log)
        return jsonify(log), 200

    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500


# --------------------
# View Logs
# --------------------
@app.route("/logs", methods=["GET"])
def get_logs():
    return jsonify(logs), 200


# --------------------
# Run Server
# --------------------
if __name__ == "__main__":
    app.run(debug=True)
