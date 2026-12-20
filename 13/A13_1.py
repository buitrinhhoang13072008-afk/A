import math
from flask import Flask, jsonify

app = Flask(__name__)


def is_prime(n: int):

    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limit = math.isqrt(n)
    for divisor in range(3, limit + 1, 2):
        if n % divisor == 0:
            return False
    return True


@app.route("/prime_number/<int:number>", methods=["GET"])
def prime_number(number: int):
    return jsonify({
        "Number": number,
        "isPrime": is_prime(number),
    })


@app.route("/prime_number/<path:raw_value>", methods=["GET"])
def prime_number_invalid(raw_value: str):
    return jsonify({
        "error": "Invalid parameter. Expected an integer.",
        "received": raw_value,
    }), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)