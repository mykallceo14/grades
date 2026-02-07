from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create DB
def init_db():
    conn = sqlite3.connect("grades.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS grades (
            name TEXT,
            grade TEXT,
            remarks TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def teacher():
    if request.method == "POST":
        name = request.form["name"]
        grade = request.form["grade"]
        remarks = request.form["remarks"]

        conn = sqlite3.connect("grades.db")
        c = conn.cursor()
        c.execute("INSERT INTO grades VALUES (?, ?, ?)", (name, grade, remarks))
        conn.commit()
        conn.close()

    return render_template("teacher.html")

@app.route("/student", methods=["GET", "POST"])
def student():
    result = None
    if request.method == "POST":
        name = request.form["name"]

        conn = sqlite3.connect("grades.db")
        c = conn.cursor()
        c.execute("SELECT grade, remarks FROM grades WHERE name=?", (name,))
        result = c.fetchone()
        conn.close()

    return render_template("student.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
