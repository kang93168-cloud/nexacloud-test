import os, sqlite3, time
from flask import Flask, jsonify

app = Flask(__name__)
BOOT_TIME = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "test.db")

def db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS counter (id INTEGER PRIMARY KEY, value INTEGER)")
    conn.execute("INSERT OR IGNORE INTO counter (id, value) VALUES (1, 0)")
    conn.commit()
    return conn

@app.route("/")
def index():
    conn = db()
    value = conn.execute("SELECT value FROM counter WHERE id=1").fetchone()[0]
    conn.close()
    return jsonify(boot_time=BOOT_TIME,
                   now=time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
                   counter=value)

@app.route("/hit")
def hit():
    conn = db()
    conn.execute("UPDATE counter SET value = value + 1 WHERE id=1")
    conn.commit()
    value = conn.execute("SELECT value FROM counter WHERE id=1").fetchone()[0]
    conn.close()
    return jsonify(counter=value)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
