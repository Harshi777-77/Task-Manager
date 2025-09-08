import tkinter as tk
from tkinter import messagebox, ttk
from backend import add_task, complete_task, undo_task, delete_task, update_task_priority, tasks, completed_stack, load_tasks

# ---------- GUI Setup ----------
root = tk.Tk()
root.title("📝 Task Management")
root.geometry("950x700")
root.configure(bg="#f0f4f7")

# ---------- Fonts & Colors ----------
title_font = ("Segoe UI", 28, "bold")
label_font = ("Segoe UI", 12)
task_font = ("Segoe UI", 12)
priority_colors = {"High":"#ef5350", "Medium":"#42a5f5", "Low":"#66bb6a"}
button_bg = "#42a5f5"
button_hover = "#64b5f6"

# ---------- Sidebar ----------
sidebar = tk.Frame(root, bg="#37474f", width=200)
sidebar.pack(side=tk.LEFT, fill=tk.Y)

def create_sidebar_button(parent, text, command, icon=None):
    btn = tk.Button(parent, text=text, font=label_font, bg="#37474f", fg="white", bd=0,
                    relief="flat", activebackground="#455a64", activeforeground="white",
                    command=command, anchor="w", padx=10)
    btn.pack(fill=tk.X, pady=5)
    btn.bind("<Enter>", lambda e: btn.config(bg="#455a64", fg="#ffeb3b"))
    btn.bind("<Leave>", lambda e: btn.config(bg="#37474f", fg="white"))
    return btn

# ---------- Main Container ----------
main_frame = tk.Frame(root, bg="#f0f4f7")
main_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

# ---------- Header with Double-Shaded Gradient ----------
header_frame = tk.Frame(main_frame, height=100)
header_frame.pack(fill=tk.X, pady=10)

gradient_top = tk.Frame(header_frame, bg="#42a5f5", height=50)
gradient_top.pack(fill=tk.X)
gradient_bottom = tk.Frame(header_frame, bg="#64b5f6", height=50)
gradient_bottom.pack(fill=tk.X)

# Shadow + Foreground title
shadow = tk.Label(header_frame, text="📝 Task Management", font=title_font,
                  bg="#64b5f6", fg="#37474f")
shadow.place(relx=0.502, rely=0.5, anchor="center")
title_label = tk.Label(header_frame, text="📝 Task Management", font=title_font,
                       bg="#64b5f6", fg="white")
title_label.place(relx=0.5, rely=0.5, anchor="center")

# ---------- Top Bar: Add Task ----------
top_bar = tk.Frame(main_frame, bg="#f0f4f7")
top_bar.pack(fill=tk.X, pady=5)

task_entry = tk.Entry(top_bar, font=label_font, width=30, bd=3, relief="groove")
task_entry.pack(side=tk.LEFT, padx=5)

priority_var = tk.StringVar(value="Medium")
priority_menu = tk.OptionMenu(top_bar, priority_var, "High", "Medium", "Low")
priority_menu.config(font=label_font)
priority_menu.pack(side=tk.LEFT, padx=5)

def animate_button(btn):
    def on_enter(e):
        btn.config(bg="#64b5f6")
    def on_leave(e):
        btn.config(bg=button_bg)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

add_button = tk.Button(top_bar, text="➕ Add Task", font=label_font, bg=button_bg, fg="white", bd=0)
add_button.pack(side=tk.LEFT, padx=5)
animate_button(add_button)

# ---------- Change Priority ----------
change_frame = tk.Frame(main_frame, bg="#f0f4f7")
change_frame.pack(fill=tk.X, pady=5)

tk.Label(change_frame, text="Task Name:", font=label_font, bg="#f0f4f7").pack(side=tk.LEFT, padx=5)
change_task_entry = tk.Entry(change_frame, font=label_font, width=20, bd=2, relief="groove")
change_task_entry.pack(side=tk.LEFT, padx=5)

tk.Label(change_frame, text="New Priority:", font=label_font, bg="#f0f4f7").pack(side=tk.LEFT, padx=5)
new_priority_var = tk.StringVar(value="Medium")
tk.OptionMenu(change_frame, new_priority_var, "High", "Medium", "Low").pack(side=tk.LEFT, padx=5)

change_priority_button = tk.Button(change_frame, text="🔄 Change Priority", font=label_font, bg="#ffb300",
                                   fg="white", bd=0)
change_priority_button.pack(side=tk.LEFT, padx=5)
animate_button(change_priority_button)

# ---------- Scrollable Task Area ----------
task_canvas = tk.Canvas(main_frame, bg="#f0f4f7", highlightthickness=0)
task_scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=task_canvas.yview)
task_scrollable_frame = tk.Frame(task_canvas, bg="#f0f4f7")

task_scrollable_frame.bind(
    "<Configure>",
    lambda e: task_canvas.configure(scrollregion=task_canvas.bbox("all"))
)
task_canvas.create_window((0,0), window=task_scrollable_frame, anchor="nw")
task_canvas.configure(yscrollcommand=task_scrollbar.set)

task_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
task_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# ---------- Success Message ----------
success_label = tk.Label(main_frame, text="", font=label_font, bg="#f0f4f7")
success_label.pack(pady=5)

# ---------- Task Display ----------
def refresh_tasks(filter_type="All"):
    for widget in task_scrollable_frame.winfo_children():
        widget.destroy()

    displayed_tasks = tasks.get_tasks_sorted()
    if filter_type == "Completed":
        displayed_tasks = [(t, "Medium") for t in reversed(completed_stack)]
    elif filter_type in ("High","Medium","Low"):
        displayed_tasks = [(t,p) for t,p in displayed_tasks if p==filter_type]

    for t,p in displayed_tasks:
        card = tk.Frame(task_scrollable_frame, bg="white", bd=1, relief="raised")
        card.pack(fill=tk.X, pady=5, padx=5)
        tk.Label(card, text=t, font=task_font, bg="white").pack(side=tk.LEFT, padx=10, pady=10)
        tk.Label(card, text="⚡"+p, font=task_font, bg=priority_colors.get(p,"#42a5f5"),
                 fg="white", width=10).pack(side=tk.RIGHT, padx=10, pady=10)

        # Hover animation for task card
        def on_enter(e, frame=card):
            frame.config(bg="#e3f2fd")
        def on_leave(e, frame=card):
            frame.config(bg="white")
        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)

# ---------- Animations ----------
def animate_label(label, text, color="#2e7d32"):
    label.config(text=text, fg=color)
    label.after(2000, lambda: label.config(text=""))

# ---------- Button Actions ----------
def add_task_action():
    task = task_entry.get().strip()
    priority = priority_var.get()
    if task:
        add_task(task, priority)
        task_entry.delete(0, tk.END)
        animate_label(success_label, f"Task '{task}' added!", "#00695c")
        refresh_tasks()

def change_priority_action_func():
    task_name = change_task_entry.get().strip()
    new_priority = new_priority_var.get()
    if not task_name:
        messagebox.showinfo("Info", "Enter task name.")
        return
    updated = update_task_priority(task_name, new_priority)
    if updated:
        animate_label(success_label, f"Priority of '{task_name}' changed to {new_priority}!", "#ffb300")
        refresh_tasks()
    else:
        messagebox.showinfo("Info", f"No task named '{task_name}' found.")

# ---------- Sidebar Filters ----------
create_sidebar_button(sidebar, "All Tasks", lambda: refresh_tasks("All"), icon="📋")
create_sidebar_button(sidebar, "Completed", lambda: refresh_tasks("Completed"), icon="✅")
create_sidebar_button(sidebar, "High Priority", lambda: refresh_tasks("High"), icon="🔥")
create_sidebar_button(sidebar, "Medium Priority", lambda: refresh_tasks("Medium"), icon="⚡")
create_sidebar_button(sidebar, "Low Priority", lambda: refresh_tasks("Low"), icon="🌿")

# ---------- Bind Buttons ----------
add_button.config(command=add_task_action)
change_priority_button.config(command=change_priority_action_func)

# ---------- Load Tasks ----------
load_tasks()
refresh_tasks()

root.mainloop()

