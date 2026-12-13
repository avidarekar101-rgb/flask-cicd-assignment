from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Flask CI/CD Assignment",
        "status": "success"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "application": "flask-cicd-assignment"
    }), 200


@app.route("/error", methods=["GET"])
def error():
    return jsonify({
        "message": "Intentional test error"
    }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)