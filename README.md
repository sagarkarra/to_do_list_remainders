# ✅ To-Do List Application & Reminders Using Python Tkinter

A simple and interactive **To-Do List Application & Reminders** developed using **Python** and **Tkinter**. This desktop application allows users to create, edit, complete, and delete tasks through an intuitive graphical interface. Tasks are automatically saved in a JSON file, ensuring that your to-do list is preserved even after closing the application.

---

## 📌 Features

- ➕ Add new tasks with descriptions
- ✏️ Edit existing tasks
- 🗑️ Delete tasks with confirmation dialog
- ☑️ Mark tasks as completed or pending
- 📅 Assign due dates to tasks
- 💾 Automatic task storage using a JSON file
- 📋 Display tasks in a structured table using Treeview
- 🔄 Automatically sorts tasks by due date
- 🖥️ Clean and user-friendly graphical interface

---

## 🛠️ Technologies Used

- Python 3
- Tkinter
- ttk (Treeview Widget)
- JSON
- Messagebox
- Toplevel Windows

---

## 📂 Project Structure

```text
To-Do-List-Application/
│
├── main.py          # Main application source code
├── tasks.json       # Stores all tasks and reminders
└── README.md        # Project documentation
```

---

## 📋 Requirements

- Python 3.x

Tkinter is included with Python, so no additional installation is required.

To verify Tkinter installation:

```bash
python -m tkinter
```

---

## 🚀 How to Run

1. Download or clone the project repository.

2. Navigate to the project directory.

3. Run the application using:

```bash
python main.py
```

4. The application window will open, allowing you to manage your daily tasks.

---

## ⚙️ How the Application Works

1. Click the **Add Task** button.
2. Enter:
   - Task Description
   - Due Date (YYYY-MM-DD)
3. Click **Save** to add the task.
4. View all tasks in the table.
5. Click the checkbox (☐/☑) to mark tasks as completed.
6. Click **Edit** to modify a task.
7. Click **Delete** to remove a task.
8. All tasks are automatically saved in **tasks.json**.

---

## 🎯 Learning Outcomes

This project demonstrates:

- GUI development using Tkinter
- Working with Treeview widgets
- Event-driven programming
- JSON file handling
- CRUD (Create, Read, Update, Delete) operations
- Dialog windows using Toplevel
- Message boxes for user interaction
- Data sorting and management

---

## 💾 Data Storage

All tasks are stored locally in a **tasks.json** file.

Each task contains:

- Task Description
- Due Date
- Completion Status

Example:

```json
[
    {
        "desc": "Complete Python Project",
        "date": "2026-07-10",
        "completed": false
    }
]
```

---

## 🔮 Future Enhancements

- ⏰ Reminder notifications
- 🔔 Alarm for due tasks
- 🌙 Dark mode
- 🔍 Search tasks
- 📂 Task categories
- ⭐ Priority levels
- 📊 Progress tracking
- 📅 Calendar integration
- ☁️ Cloud backup
- 📤 Export tasks to PDF or Excel

---

## ⚠️ Limitations

- Due dates are stored as text and are not validated.
- Reminder notifications are not implemented.
- No user authentication.
- Tasks are stored locally only.
- No recurring task support.
