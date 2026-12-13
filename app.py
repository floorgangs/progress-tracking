import sqlite3
from flask import Flask, render_template 

app = Flask(__name__)
DATABASE = "progress.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db()
    workouts = conn.execute(
        "SELECT * FROM workouts ORDER BY date DESC, id DESC"
    ).fetchall()            # Take all rows, newest first
    conn.close()            # Close when done
    return render_template('index.html', workouts=workouts)

if __name__ == '__main__':
    app.run(debug=True)