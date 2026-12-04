from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("notes.db")
    conn.row_factory = sqlite3.Row
    return conn

# Create database table automatically
with get_db() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/notes", methods=["GET"])
def get_notes():
    with get_db() as conn:
        notes = conn.execute(
            "SELECT * FROM notes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(note) for note in notes])

@app.route("/notes", methods=["POST"])
def save_note():
    data = request.get_json(silent=True) or {}
    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Note cannot be empty"}), 400

    with get_db() as conn:
        conn.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (content,)
        )

    return jsonify({"message": "Note saved successfully!"}), 201

if __name__ == "__main__":
    app.run(debug=True)
