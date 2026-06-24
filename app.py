from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS incidents(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        incident_type TEXT,
        severity TEXT,
        description TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        incident_type = request.form["incident_type"]
        severity = request.form["severity"]
        description = request.form["description"]

        conn = sqlite3.connect("incidents.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO incidents
        (incident_type, severity, description)
        VALUES (?, ?, ?)
        """,
        (incident_type, severity, description))

        conn.commit()
        conn.close()

        return redirect("/incidents")

    return render_template("index.html")


@app.route("/incidents")
def incidents():

    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM incidents")
    data = cursor.fetchall()

    conn.close()

    return render_template(
        "incidents.html",
        incidents=data
    )

if __name__ == "__main__":
    app.run(debug=True)
