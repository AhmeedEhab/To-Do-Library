import tkinter as tk
from tkinter import messagebox
import json
import os

# ملف حفظ المهام
TASKS_FILE = "tasks.json"

# تحميل المهام من الملف
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# حفظ المهام في الملف
def save_tasks():
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

# إضافة مهمة
def add_task():
    task = entry.get().strip()
    if task:
        tasks.append({"text": task, "done": False})
        save_tasks()
        entry.delete(0, tk.END)
        update_list()
    else:
        messagebox.showwarning("تحذير", "اكتب مهمة الأول!")

# حذف مهمة
def delete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        tasks.pop(index)
        save_tasks()
        update_list()
    else:
        messagebox.showwarning("تحذير", "اختار مهمة عشان تمسحها!")

# تحديث القايمة
def update_list():
    listbox.delete(0, tk.END)
    for i, task in enumerate(tasks):
        status = "✅" if task["done"] else "❌"
        listbox.insert(tk.END, f"{status} {task['text']}")

# تبديل حالة المهمة (تمت أو لا)
def toggle_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        tasks[index]["done"] = not tasks[index]["done"]
        save_tasks()
        update_list()

# تحميل المهام عند التشغيل
tasks = load_tasks()

# إعداد النافذة
root = tk.Tk()
root.title("📋 قايمة مهامي اليومية")
root.geometry("400x500")
root.configure(bg="#f0f0f0")

# عنوان
title = tk.Label(root, text="قايمة المهام", font=("Arial", 16, "bold"), bg="#f0f0f0")
title.pack(pady=10)

# حقل إدخال
entry = tk.Entry(root, width=35, font=("Arial", 12))
entry.pack(pady=5)

# زر إضافة
add_btn = tk.Button(root, text="➕ أضف مهمة", command=add_task, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
add_btn.pack(pady=5)

# قايمة المهام
listbox = tk.Listbox(root, width=50, height=15, font=("Arial", 11))
listbox.pack(pady=10)

# أزرار التحكم
btn_frame = tk.Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=5)

done_btn = tk.Button(btn_frame, text="✅ تم / لم تتم", command=toggle_task, bg="#2196F3", fg="white")
done_btn.pack(side=tk.LEFT, padx=5)

delete_btn = tk.Button(btn_frame, text="🗑️ حذف", command=delete_task, bg="#f44336", fg="white")
delete_btn.pack(side=tk.LEFT, padx=5)

# تحديث القايمة أول مرة
update_list()

# تشغيل البرنامج
root.mainloop()