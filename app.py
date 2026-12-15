import sqlite3
from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)
DATABASE = "progress.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db()
    workouts = conn.execute(
        "SELECT * FROM workouts ORDER BY date DESC, id DESC"
    ).fetchall()            # Take all rows, newest first
    conn.close()            # Close when done
    return render_template('index.html', workouts=workouts)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        date = request.form["date"]
        exercise = request.form["exercise"]
        sets = request.form["sets"]
        reps = request.form["reps"]
        note = request.form["note"]

        conn = get_db()
        conn.execute(
            "INSERT INTO workouts (date, exercise, sets, reps, note) VALUES (?, ?, ?, ?, ?)",
            (date, exercise, sets, reps, note),
        )
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    
    return render_template("add.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = get_db()
    workout = conn.execute("SELECT * FROM workouts WHERE id = ?", (id,)).fetchone()
    conn.close()
    if workout is None:
        abort(404)

    if request.method =="POST":
        date = request.form["date"]
        exercise = request.form["exercise"]
        sets = request.form["sets"]
        reps = request.form["reps"]
        note = request.form["note"]

        conn = get_db()
        conn.execute(
            "UPDATE workouts SET date = ?, exercise = ?, sets = ?, reps = ?, note = ? WHERE id=? ",
            (date, exercise, sets, reps, note, id),
        )
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    return render_template("edit.html", workout=workout)

@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    conn = get_db()
    workout = conn.execute("SELECT * FROM workouts WHERE id = ?", (id,)).fetchone()
    conn.close()
    if workout is None:
        abort(404)
    conn = get_db()
    conn.execute(
        "DELETE FROM workouts WHERE id=? ",
        (id,),
        )
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


if __name__ == '__main__':
    app.run(debug=True) 