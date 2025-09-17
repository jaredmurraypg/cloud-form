
from flask import Flask, request
import sqlite3, uuid, datetime, os

app = Flask(__name__)
DB_FILE = os.path.join(os.getcwd(), "messages.db")

def init_db():
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id TEXT PRIMARY KEY,
            topic TEXT,
            message TEXT,
            alias TEXT,
            created_at TEXT
        )
    """)
    con.commit(); con.close()

init_db()

form_html = """
<h2>Production Webform (Replit)</h2>
<form method="POST" action="/submit">
  Topic: <input type="text" name="topic"><br><br>
  Message: <textarea name="message" rows="5" cols="40"></textarea><br><br>
  Alias (no emails/phone #s): <input type="text" name="alias"><br><br>
  <input type="submit" value="Submit">
</form>
<p><a href="/items">View stored items (JSON)</a></p>
"""

@app.route("/")
def index():
    return form_html

@app.route("/submit", methods=["POST"])
def submit():
    topic = request.form.get("topic","").strip()
    message = request.form.get("message","").strip()
    alias = request.form.get("alias","").strip()
    row_id = str(uuid.uuid4())
    created_at = datetime.datetime.utcnow().isoformat()

    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute("INSERT INTO messages VALUES (?,?,?,?,?)",
                (row_id, topic, message, alias, created_at))
    con.commit(); con.close()
    return f"Saved in Replit DB ✅ (id={row_id})"

@app.route("/items")
def items():
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute("SELECT * FROM messages")
    rows = cur.fetchall()
    con.close()
    return {"messages": rows}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=81)
