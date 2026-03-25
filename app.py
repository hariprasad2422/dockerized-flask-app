from flask import Flask, jsonify
import socket
import platform
import datetime
import os

app = Flask(__name__)

@app.route("/")
def system_info():
    return jsonify({
        "message": "🚀 Docker System Info API",
        "hostname": socket.gethostname(),
        "platform": platform.system(),
        "platform_version": platform.version(),
        "environment": os.getenv("ENV", "development"),
        "timestamp": datetime.datetime.utcnow().isoformat()
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
