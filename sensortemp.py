from flask import Flask, request, jsonify

from datetime import datetime

app = Flask(__name__)

@app.route("/api/sensor", methods=['POST'])
def receive_data():
    data = request.get_json()
    temperature = data.get("temperature")
    humidity = data.get("humidity")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return jsonify({"status": "success", "data": data,
        "timestamp": timestamp})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)