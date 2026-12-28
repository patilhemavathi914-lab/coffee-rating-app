

from flask import Flask, jsonify, send_from_directory
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("coffee.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM items"
    ).fetchone()[0]

    if count == 0:
        coffees = [
            ("Espresso",),
            ("Cappuccino",),
            ("Latte",),
            ("Americano",),
            ("Mocha",),
            ("Cold Coffee",)
        ]

        conn.executemany(
            "INSERT INTO items (name) VALUES (?)",
            coffees
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")


@app.route("/script.js")
def javascript():
    return send_from_directory(".", "script.js")


@app.route("/items", methods=["GET"])
def get_items():
    conn = get_db()

    items = conn.execute(
        "SELECT * FROM items ORDER BY votes DESC, id ASC"
    ).fetchall()

    conn.close()

    return jsonify([dict(item) for item in items])


@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote(item_id):
    conn = get_db()

    cursor = conn.execute(
        "UPDATE items SET votes = votes + 1 WHERE id = ?",
        (item_id,)
    )

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Coffee not found"}), 404

    item = conn.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    conn.commit()
    conn.close()

    return jsonify(dict(item))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)

