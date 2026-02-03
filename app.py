from flask import Flask, request, jsonify
from helpers import greet, calculate_total

app = Flask(__name__)

@app.route("/greet", methods=["GET"])
def api_greet():
    name = request.args.get("name", "")
    message = greet(name)
    return jsonify({"greeting": message})

@app.route("/add", methods=["GET"])
def api_add():
    try:
        a = float(request.args.get("a"))
        b = float(request.args.get("b"))
        total = calculate_total(a, b)
        return jsonify({"total": total})
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid or missing numbers"}), 400

if __name__ == "__main__":
    app.run(debug=True)