from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

app = Flask(__name__)
app.secret_key = "change-this-demo-secret"

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        data = (
            request.form.get("full_name", "").strip(),
            request.form.get("age", "").strip(),
            request.form.get("gender", "").strip(),
            request.form.get("phone", "").strip(),
            request.form.get("email", "").strip(),
            request.form.get("city", "").strip(),
        )
        if not all(data):
            flash("Please fill in all fields.", "error")
            return render_template("register.html")
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO donors (full_name, age, gender, phone, email, city)
                   VALUES (%s, %s, %s, %s, %s, %s)""", data
            )
            conn.commit()
            cursor.close()
            conn.close()
            flash("Donor registration saved successfully.", "success")
            return redirect(url_for("register"))
        except Error as exc:
            flash(f"Database error: {exc}", "error")
    return render_template("register.html")

@app.route("/donors")
def donors():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM donors ORDER BY created_at DESC")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template("donors.html", donors=rows)
    except Error as exc:
        flash(f"Could not load donor records: {exc}", "error")
        return render_template("donors.html", donors=[])

@app.post("/donors/delete/<int:donor_id>")
def delete_donor(donor_id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM donors WHERE donor_id = %s", (donor_id,))
        conn.commit()
        cursor.close()
        conn.close()
        flash("Donor record deleted.", "success")
    except Error as exc:
        flash(f"Database error: {exc}", "error")
    return redirect(url_for("donors"))

if __name__ == "__main__":
    app.run(debug=True)
