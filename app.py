from flask import Flask, render_template 

app = Flask(__name__)

@app.route('/')
def index():
    workouts = [
        {"date": "2023-01-01", "exercise": "push up", "sets": 1, "reps": 10, "note": "Good form"},
        {"date": "2023-01-02", "exercise": "Squats", "sets": 1, "reps": 15, "note": "Feeling strong"},
        {"date": "2023-01-03", "exercise": "Pull ups", "sets": 1, "reps": 5, "note": "Need to improve grip strength"},
    ]   
    return render_template('index.html', workouts=workouts)

if __name__ == '__main__':
    app.run(debug=True)