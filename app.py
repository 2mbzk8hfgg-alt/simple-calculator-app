from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json(silent=True) or {}
    try:
        a = float(data.get("a"))
        b = float(data.get("b"))
        op = data.get("op")

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                return jsonify({"error": "0では割れません"}), 400
            result = a / b
        else:
            return jsonify({"error": "計算方法が正しくありません"}), 400

        if result.is_integer():
            result = int(result)
        return jsonify({"result": result})
    except (TypeError, ValueError):
        return jsonify({"error": "数字を入力してください"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
