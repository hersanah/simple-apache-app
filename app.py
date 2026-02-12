from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify(
        message="🚀 Python backend running behind ALB with ACM",
        service="apache-python-ecs-app"
    )

@app.route("/api/info")
def info():
    return jsonify(
        app="Sample ECS Backend",
        language="Python",
        framework="Flask"
    )

@app.route("/api/time")
def time():
    return jsonify(
        server_time=datetime.now(datetime.timezone.utc).isoformat() + "Z"
    )

@app.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
