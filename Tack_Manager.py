import sqlite3
import tkinter as tk
from tkinter import messagebox


# 1. Создание базы данных и таблицы
def create_db():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS tasks
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  task_name TEXT NOT NULL,
                  description TEXT,
                  due_date TEXT,
                  status TEXT)''')
    conn.commit()
    conn.close()

# 2. Функция для добавления задачи в базу данных
def add_task(task_name, description, due_date, status):
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute("INSERT INTO tasks (task_name, description, due_date, status) VALUES (?, ?, ?, ?)",
              (task_name, description, due_date, status))
    conn.commit()
    conn.close()

# 3. Функция для получения всех задач из базы данных
def get_tasks():
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute("SELECT * FROM tasks")
    tasks = c.fetchall()
    conn.close()
    return tasks

# 4. Функция для редактирования задачи
def edit_task(task_id, task_name, description, due_date, status):
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute("UPDATE tasks SET task_name=?, description=?, due_date=?, status=? WHERE id=?",
              (task_name, description, due_date, status, task_id))
    conn.commit()
    conn.close()

# 5. Функция для удаления задачи
def delete_task(task_id):
    conn = sqlite3.connect('tasks.db')
    c = conn.cursor()
    c.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()

# 6. Создание интерфейса с помощью tkinter
def create_gui():
    root = tk.Tk()
    root.title("Система управления задачами")

    # Создание формы для добавления задачи
    def add_task_gui():
        task_name = task_name_entry.get()
        description = description_entry.get()
        due_date = due_date_entry.get()
        status = status_entry.get()
        
        if task_name:
            add_task(task_name, description, due_date, status)
            update_task_list()
        else:
            messagebox.showwarning("Ошибка", "Название задачи не может быть пустым!")

    # Обновление списка задач
    def update_task_list():
        tasks = get_tasks()
        for widget in task_list_frame.winfo_children():
            widget.destroy()

        for task in tasks:
            task_str = f"{task[1]} - {task[4]} (Due: {task[3]})"
            task_label = tk.Label(task_list_frame, text=task_str)
            task_label.grid(sticky="W")
            edit_button = tk.Button(task_list_frame, text="Редактировать", command=lambda t=task: edit_task_gui(t))
            edit_button.grid(sticky="E", padx=5)
            delete_button = tk.Button(task_list_frame, text="Удалить", command=lambda t=task: delete_task_gui(t))
            delete_button.grid(sticky="E", padx=5)

    # Функция для редактирования задачи
    def edit_task_gui(task):
        edit_window = tk.Toplevel(root)
        edit_window.title("Редактирование задачи")
        
        tk.Label(edit_window, text="Название задачи").pack()
        task_name_entry = tk.Entry(edit_window)
        task_name_entry.insert(0, task[1])
        task_name_entry.pack()
        
        tk.Label(edit_window, text="Описание").pack()
        description_entry = tk.Entry(edit_window)
        description_entry.insert(0, task[2])
        description_entry.pack()
        
        tk.Label(edit_window, text="Дата завершения").pack()
        due_date_entry = tk.Entry(edit_window)
        due_date_entry.insert(0, task[3])
        due_date_entry.pack()
        
        tk.Label(edit_window, text="Статус").pack()
        status_entry = tk.Entry(edit_window)
        status_entry.insert(0, task[4])
        status_entry.pack()
        
        def save_changes():
            edit_task(task[0], task_name_entry.get(), description_entry.get(), due_date_entry.get(), status_entry.get())
            edit_window.destroy()
            update_task_list()

        save_button = tk.Button(edit_window, text="Сохранить", command=save_changes)
        save_button.pack()

    # Функция для удаления задачи
    def delete_task_gui(task):
        delete_task(task[0])
        update_task_list()

    # Ввод новой задачи
    tk.Label(root, text="Название задачи").pack()
    task_name_entry = tk.Entry(root)
    task_name_entry.pack()
    
    tk.Label(root, text="Описание").pack()
    description_entry = tk.Entry(root)
    description_entry.pack()

    tk.Label(root, text="Дата завершения").pack()
    due_date_entry = tk.Entry(root)
    due_date_entry.pack()

    tk.Label(root, text="Статус").pack()
    status_entry = tk.Entry(root)
    status_entry.pack()

    add_button = tk.Button(root, text="Добавить задачу", command=add_task_gui)
    add_button.pack()

    # Список задач
    task_list_frame = tk.Frame(root)
    task_list_frame.pack()

    update_task_list()

    root.mainloop()


if __name__ == "__main__":
    create_db()
    create_gui()
