import os
from typing import Optional

from flask import Flask, jsonify
import mysql.connector
from mysql.connector import Error

MYSQL_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "127.0.0.1"),
    "port": int(os.getenv("MYSQL_PORT", "3306")),
    "database": os.getenv("MYSQL_DATABASE", "db_flight_game"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", "Hoang"),
    "autocommit": True,
    "connection_timeout": 3,
}

app = Flask(__name__)
app.json.sort_keys = False


def fetch_airport_by_icao(icao_code: str) -> Optional[dict[str, Optional[str]]]:
    """Fetch an airport's ICAO code, name, and municipality from MySQL."""
    connection = None
    cursor = None
    try:
        connection = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        query = "SELECT ident, name, municipality FROM airport WHERE ident = %s"
        cursor.execute(query, (icao_code,))
        row = cursor.fetchone()
        if not row:
            return None

        ident, name, municipality = row
        return {
            "ICAO": ident,
            "Name": name,
            "Location": municipality,
        }
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


@app.route("/airport", methods=["GET"])
@app.route("/airport/", methods=["GET"])
def airport_missing():
    return jsonify({"error": "ICAO code is required. Example: /airport/EFHK"}), 400


@app.route("/airport/<string:icao_code>", methods=["GET"])
def get_airport(icao_code: str):
    normalized_icao = icao_code.strip().upper()
    if not normalized_icao:
        return jsonify({"error": "ICAO code cannot be empty."}), 400

    try:
        airport = fetch_airport_by_icao(normalized_icao)
    except Error as exc:
        return jsonify({
            "error": "Database connection or query failed.",
            "details": str(exc),
        }), 500

    if airport is None:
        return jsonify({
            "error": f"No airport found with ICAO code '{normalized_icao}'.",
            "ICAO": normalized_icao,
        }), 404

    return jsonify(airport)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

