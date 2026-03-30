# ✦ TaskFlow — Flask To-Do App

A clean, full-featured To-Do web application built with **Python Flask** and **SQLite**.  
Built as a mini full-stack project for BTech Semester 4 — Python Full Stack Development.

---

## 🖥️ Features

- ✅ Add tasks with title and description
- ✅ Mark tasks as complete / pending (toggle)
- ✅ Edit existing tasks
- ✅ Delete tasks with confirmation
- ✅ Filter tasks — All / Pending / Completed
- ✅ Stats dashboard — Total, Done, Pending counts
- ✅ Flash messages for all actions
- ✅ Persistent storage with SQLite
- ✅ Responsive dark-themed UI

---

## 🛠️ Tech Stack

| Layer    | Technology          |
|----------|---------------------|
| Backend  | Python 3, Flask     |
| Database | SQLite3             |
| Frontend | HTML, CSS, Jinja2   |
| Tools    | Virtual Environment |

---

## 📁 Project Structure

```
todo_app/
├── app.py               # Main Flask app — all routes and logic
├── requirements.txt     # Python dependencies
├── .gitignore           # Files excluded from Git
├── README.md            # This file
├── templates/
│   ├── index.html       # Home page — task list, stats, filters
│   └── edit.html        # Edit task page
└── static/
    └── style.css        # Stylesheet — dark theme
```

> **Note:** `todo.db` and `venv/` are excluded via `.gitignore` and will not appear in this repo.
> The database is created automatically when you run the app for the first time.

---

## ⚙️ How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/todo-app.git
cd todo-app
```

### 2. Create a virtual environment
```bash
python -m venv venv
```

### 3. Activate the virtual environment
```bash
# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the app
```bash
python app.py
```

### 6. Open in browser
```
http://127.0.0.1:5000
```

The SQLite database (`todo.db`) is created automatically on first run — no setup needed!

---

## 🔗 Routes

| URL              | Method   | Description           |
|------------------|----------|-----------------------|
| `/`              | GET      | Home — list all tasks |
| `/add`           | POST     | Add a new task        |
| `/complete/<id>` | GET      | Toggle task status    |
| `/edit/<id>`     | GET/POST | Edit a task           |
| `/delete/<id>`   | GET      | Delete a task         |

---

## 📚 Syllabus Topics Covered

- Flask Framework — Routing, HTTP Methods, URL Building
- Jinja2 Templates — Variables, loops, conditionals
- Flask App with SQLite3 database connectivity
- Flash Messages and error handling
- Virtual Environment setup
- Static file serving

---

## 👨‍💻 Author

**Shivans Vishwakarma**  
BTech — Semester 4  
Parul University
