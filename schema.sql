DROP TABLE IF EXISTS workouts;

CREATE TABLE workouts (
    id INTERGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    exercise TEXT NOT NULL,
    sets INTEGER NOT NULL,
    reps INTEGER NOT NULL,
    note TEXT
);

INSERT INTO workouts (date, exercise, sets, reps, note) VALUES
('2024-06-01', 'handstand push up', 3, 10, 'Felt strong today'),
('2024-06-02', 'Squats', 4, 8, 'Legs were sore from yesterday'),
('2024-06-03', 'pseudo push up', 5, 5, 'Good form'),
('2024-06-04', 'Pull-ups', 3, 12, 'Struggled with the last few reps'),
('2024-06-05', 'front lever raise', 4, 10, 'lats feel kindda week today');
