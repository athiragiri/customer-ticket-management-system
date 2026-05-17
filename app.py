from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# ---------------- DATABASE ----------------
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            category TEXT,
            issue TEXT,
            status TEXT,
            created_date TEXT,
            resolved_date TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------------- HOME ----------------
@app.route("/")
def index():
    conn = get_db()
    tickets = conn.execute("SELECT * FROM tickets").fetchall()
    conn.close()

    total = len(tickets)
    open_t = len([t for t in tickets if t["status"] == "Open"])
    progress = len([t for t in tickets if t["status"] == "In Progress"])
    resolved = len([t for t in tickets if t["status"] == "Resolved"])

    processed = []

    for t in tickets:
        resolution_days = None
        if t["resolved_date"]:
            start = datetime.strptime(t["created_date"], "%Y-%m-%d")
            end = datetime.strptime(t["resolved_date"], "%Y-%m-%d")
            resolution_days = (end - start).days

        processed.append({
            **t,
            "resolution_days": resolution_days
        })

    return render_template(
        "index.html",
        tickets=processed,
        total=total,
        open_t=open_t,
        progress=progress,
        resolved=resolved
    )


# ---------------- ADD TICKET ----------------
@app.route("/add", methods=["GET", "POST"])
def add_ticket():
    if request.method == "POST":
        name = request.form["name"]
        category = request.form["category"]
        issue = request.form["issue"]

        conn = get_db()
        conn.execute("""
            INSERT INTO tickets (name, category, issue, status, created_date)
            VALUES (?, ?, ?, ?, ?)
        """, (name, category, issue, "Open", datetime.today().strftime("%Y-%m-%d")))
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add.html")


# ---------------- UPDATE STATUS ----------------
@app.route("/update/<int:id>/<status>")
def update(id, status):
    conn = get_db()

    if status == "Resolved":
        conn.execute("""
            UPDATE tickets
            SET status=?, resolved_date=?
            WHERE id=?
        """, (status, datetime.today().strftime("%Y-%m-%d"), id))
    else:
        conn.execute("UPDATE tickets SET status=? WHERE id=?", (status, id))

    conn.commit()
    conn.close()
    return redirect("/")


# ---------------- SEARCH ----------------
@app.route("/search", methods=["GET", "POST"])
def search():
    results = []

    if request.method == "POST":
        query = request.form["query"]

        conn = get_db()
        results = conn.execute(
            "SELECT * FROM tickets WHERE name LIKE ?",
            ('%' + query + '%',)
        ).fetchall()
        conn.close()

    return render_template("search.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)