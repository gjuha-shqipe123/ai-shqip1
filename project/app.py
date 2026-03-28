from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Hello! Your API is live on Render 🚀"})

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

# Add your routes below 👇
# Example:
# @app.route("/api/data", methods=["GET"])
# def get_data():
#     return jsonify({"data": "your data here"})

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
