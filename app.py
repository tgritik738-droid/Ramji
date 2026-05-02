from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

with open("data.json", "r") as f:
    data = json.load(f)

@app.route("/lookup")
def lookup():
    number = request.args.get("number")

    if not number:
        return jsonify({"status": "error", "message": "number required"})

    if number in data:
        return jsonify({
            "status": "success",
            "number": number,
            "data": data[number]
        })

    return jsonify({"status": "not_found"})

# ✅ IMPORTANT FIX FOR RENDER
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)