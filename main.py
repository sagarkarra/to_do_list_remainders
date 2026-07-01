import json
import tkinter as tk
from tkinter import messagebox, ttk


class TodoApp:

    def __init__(self, root):
        self.root = root
        self.root.title("My To-Do List")
        self.root.geometry("680x500")  # Sized to fit everything cleanly
        self.root.configure(bg="#f5f5f5")

        self.tasks = []
        self.load_tasks()

        # Title
        title_label = tk.Label(
            root, text="My To-Do List", font=("Arial", 18, "bold"), bg="#f5f5f5"
        )
        title_label.pack(pady=10)

        # Add Task Button at top
        add_btn = tk.Button(
            root,
            text="Add Task",
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=15,
            pady=5,
            command=self.open_add_task_dialog,
        )
        add_btn.pack(pady=10)

        # Main Frame for Table
        frame = tk.Frame(root, bg="#f5f5f5")
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Configure Style
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 11), rowheight=32)
        style.map("Treeview", foreground=[("selected", "black")])

        # Treeview Columns
        columns = ("status", "desc", "date", "actions")
        self.tree = ttk.Treeview(
            frame, columns=columns, show="headings", selectmode="browse"
        )

        self.tree.heading("status", text="Status", anchor=tk.CENTER)
        self.tree.heading("desc", text="Task Description", anchor=tk.W)
        self.tree.heading("date", text="Due Date", anchor=tk.CENTER)
        self.tree.heading("actions", text="Actions", anchor=tk.CENTER)

        # Adjusted widths carefully so text doesn't cut off
        self.tree.column("status", width=60, minwidth=50, anchor=tk.CENTER)
        self.tree.column("desc", width=250, minwidth=180, anchor=tk.W)
        self.tree.column("date", width=110, minwidth=90, anchor=tk.CENTER)
        self.tree.column("actions", width=180, minwidth=160, anchor=tk.CENTER)

        self.tree.pack(fill=tk.BOTH, expand=True)

        # Bind click event
        self.tree.bind("<ButtonRelease-1>", self.on_tree_click)

        # Row formatting styles
        self.tree.tag_configure("normal", font=("Arial", 11))
        self.tree.tag_configure(
            "completed", font=("Arial", 11, "overstrike"), foreground="gray"
        )

        # Render tasks
        self.update_table()

    def open_add_task_dialog(self, edit_index=None):
        """Opens a popup window to capture Description and Due Date"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Task" if edit_index is not None else "Add New Task")
        dialog.geometry("350x200")
        dialog.resizable(False, False)
        dialog.grab_set()

        dialog.geometry(
            f"+{self.root.winfo_x() + 100}+{self.root.winfo_y() + 100}"
        )

        tk.Label(dialog, text="Task Description:", font=("Arial", 10)).pack(
            pady=(15, 2)
        )
        desc_entry = tk.Entry(dialog, width=35, font=("Arial", 11))
        desc_entry.pack(pady=2)

        tk.Label(
            dialog, text="Due Date (YYYY-MM-DD):", font=("Arial", 10)
        ).pack(pady=(10, 2))
        date_entry = tk.Entry(dialog, width=35, font=("Arial", 11))
        date_entry.pack(pady=2)

        if edit_index is not None:
            desc_entry.insert(0, self.tasks[edit_index]["desc"])
            date_entry.insert(0, self.tasks[edit_index]["date"])

        def save_action():
            desc = desc_entry.get().strip()
            date = date_entry.get().strip()
            if not desc:
                messagebox.showwarning("Warning", "Task cannot be empty!")
                return

            if edit_index is not None:
                self.tasks[edit_index]["desc"] = desc
                self.tasks[edit_index]["date"] = (
                    date if date else "No Due Date"
                )
            else:
                self.tasks.append(
                    {
                        "desc": desc,
                        "date": date if date else "No Due Date",
                        "completed": False,
                    }
                )

            self.sort_and_save()
            dialog.destroy()

        save_btn = tk.Button(
            dialog,
            text="Save",
            width=10,
            bg="#2196F3",
            fg="white",
            command=save_action,
        )
        save_btn.pack(pady=15)

    def sort_and_save(self):
        """Sorts tasks by due date and saves to JSON."""
        self.tasks.sort(
            key=lambda x: (
                x["date"] == "No Due Date",
                x["date"].lower(),
                x["desc"].lower(),
            )
        )
        self.save_tasks()
        self.update_table()

    def update_table(self):
        """Refreshes the treeview display table rows."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for idx, task in enumerate(self.tasks):
            status_icon = "☑" if task["completed"] else "☐"
            tag = "completed" if task["completed"] else "normal"

            # Added colored circle emojis for Blue (Edit) and Red (Delete)
            action_text = "🔵 Edit  |  🔴 Delete"

            self.tree.insert(
                "",
                tk.END,
                iid=str(idx),
                values=(status_icon, task["desc"], task["date"], action_text),
                tags=(tag,),
            )

    def on_tree_click(self, event):
        """Detects column cell clicks for Status, Edit, and Delete triggers."""
        region = self.tree.identify_region(event.x, event.y)
        if region != "cell":
            return

        column = self.tree.identify_column(event.x)
        row_id = self.tree.identify_row(event.y)

        if not row_id:
            return

        idx = int(row_id)

        # Checkbox column clicked
        if column == "#1":
            self.tasks[idx]["completed"] = not self.tasks[idx]["completed"]
            self.save_tasks()
            self.update_table()

        # Actions column clicked
        elif column == "#4":
            bbox = self.tree.bbox(row_id, column)
            if not bbox:
                return
            click_x_inside_cell = event.x - bbox[0]

            # Since the width is 180, splitting around 90 allows perfect alignment for clicks
            if click_x_inside_cell < 90:
                self.open_add_task_dialog(edit_index=idx)
            else:
                if messagebox.askyesno(
                    "Confirm", "Are you sure you want to delete this task?"
                ):
                    self.tasks.pop(idx)
                    self.sort_and_save()

    def save_tasks(self):
        with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump(self.tasks, file, ensure_ascii=False, indent=4)

    def load_tasks(self):
        try:
            with open("tasks.json", "r", encoding="utf-8") as file:
                self.tasks = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()