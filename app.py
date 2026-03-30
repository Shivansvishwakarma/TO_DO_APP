from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

DATABASE = 'todo.db'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()

@app.route('/')
def index():
    filter_status = request.args.get('filter', 'all')
    conn = get_db()
    if filter_status == 'pending':
        tasks = conn.execute("SELECT * FROM tasks WHERE status='pending' ORDER BY created_at DESC").fetchall()
    elif filter_status == 'completed':
        tasks = conn.execute("SELECT * FROM tasks WHERE status='completed' ORDER BY created_at DESC").fetchall()
    else:
        tasks = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC").fetchall()
    
    total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    completed = conn.execute("SELECT COUNT(*) FROM tasks WHERE status='completed'").fetchone()[0]
    pending = total - completed
    conn.close()
    return render_template('index.html', tasks=tasks, filter_status=filter_status,
                           total=total, completed=completed, pending=pending)

@app.route('/add', methods=['POST'])
def add_task():
    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    if not title:
        flash('Task title cannot be empty!', 'error')
        return redirect(url_for('index'))
    conn = get_db()
    conn.execute("INSERT INTO tasks (title, description) VALUES (?, ?)", (title, description))
    conn.commit()
    conn.close()
    flash('Task added successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    conn = get_db()
    task = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
    if task:
        new_status = 'pending' if task['status'] == 'completed' else 'completed'
        conn.execute("UPDATE tasks SET status=? WHERE id=?", (new_status, task_id))
        conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    conn = get_db()
    conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    flash('Task deleted!', 'success')
    return redirect(url_for('index'))

@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit_task(task_id):
    conn = get_db()
    task = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        if not title:
            flash('Task title cannot be empty!', 'error')
            return redirect(url_for('edit_task', task_id=task_id))
        conn.execute("UPDATE tasks SET title=?, description=? WHERE id=?", (title, description, task_id))
        conn.commit()
        conn.close()
        flash('Task updated!', 'success')
        return redirect(url_for('index'))
    conn.close()
    return render_template('edit.html', task=task)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
