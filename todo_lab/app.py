import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DB_NAME = "todo.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, is_done FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()
    conn.close()

    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    title = request.form.get("title", "").strip()
    if title == "":
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, is_done FROM tasks ORDER BY id DESC")
        tasks = cursor.fetchall()
        conn.close()

        return render_template('index.html', tasks=tasks, error="Введите название задачи")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    conn.commit()
    conn.close()

    return redirect(url_for('index'))

@app.route('/delete/<int:id>', methods=['POST'])
def delete_task(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for('index'))


@app.route('/toggle/<int:id>', methods=['POST'])
def toggle_task(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET is_done = 1 - is_done WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))
if __name__ == "__main__":
    app.run(debug=True)