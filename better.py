"""
DailyFlow - نسخه بهتر
اضافه شدن تاریخ و دسته‌بندی ساده
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class BetterTodo:
    def __init__(self, root):
        self.root = root
        self.root.title("مدیریت کارهای روزانه")
        self.root.geometry("500x600")
        self.root.configure(bg='#f0f8ff')
        
        self.tasks = []
        
        # ========== هدر ==========
        header = tk.Frame(self.root, bg='#87ceeb', height=70)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(header, text="✨ To Do List ✨", 
                font=('B Nazanin', 20, 'bold'),
                bg='#87ceeb', fg='white').pack(expand=True)
        
        # تاریخ
        today = datetime.now().strftime("%Y/%m/%d")
        tk.Label(self.root, text=today, font=('B Nazanin', 12),
                bg='#f0f8ff', fg='#4682b4').pack(pady=5)
        
        # ========== فرم اضافه کردن ==========
        form_frame = tk.Frame(self.root, bg='#f0f8ff')
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="کار جدید:", font=('B Nazanin', 11),
                bg='#f0f8ff').grid(row=0, column=0, padx=5, pady=5)
        
        self.entry = tk.Entry(form_frame, width=30, font=('B Nazanin', 11))
        self.entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="دسته:", font=('B Nazanin', 11),
                bg='#f0f8ff').grid(row=1, column=0, padx=5, pady=5)
        
        self.category = ttk.Combobox(form_frame, values=['کار', 'خونه', 'درس', 'خرید'],
                                     width=27, font=('B Nazanin', 10))
        self.category.set('کار')
        self.category.grid(row=1, column=1, padx=5, pady=5)
        
        # دکمه اضافه
        tk.Button(form_frame, text="➕ اضافه کن", command=self.add_task,
                 bg='#32cd32', fg='white', font=('B Nazanin', 10, 'bold'),
                 width=15).grid(row=2, column=0, columnspan=2, pady=10)
        
        # ========== لیست کارها ==========
        list_frame = tk.LabelFrame(self.root, text="📋 لیست کارها",
                                   font=('B Nazanin', 12, 'bold'),
                                   bg='white')
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # ستون‌ها
        columns = ('کار', 'دسته', 'تاریخ')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=10)
        
        self.tree.heading('کار', text='کار')
        self.tree.heading('دسته', text='دسته')
        self.tree.heading('تاریخ', text='تاریخ')
        
        self.tree.column('کار', width=180)
        self.tree.column('دسته', width=100)
        self.tree.column('تاریخ', width=100)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # ========== دکمه‌ها ==========
        btn_frame = tk.Frame(self.root, bg='#f0f8ff')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="✅ انجام شد", command=self.mark_done,
                 bg='#1e90ff', fg='white', width=12).pack(side='left', padx=5)
        
        tk.Button(btn_frame, text="❌ حذف", command=self.delete_task,
                 bg='#ff4444', fg='white', width=12).pack(side='left', padx=5)
        
        # نوار وضعیت
        self.status = tk.Label(self.root, text="", bg='#f0f8ff', fg='#4682b4')
        self.status.pack()
        
        self.update_status()
    
    def add_task(self):
        task = self.entry.get().strip()
        if task:
            today = datetime.now().strftime("%Y/%m/%d")
            self.tasks.append({
                'task': task,
                'category': self.category.get(),
                'date': today,
                'done': False
            })
            self.entry.delete(0, tk.END)
            self.update_list()
            self.update_status()
    
    def mark_done(self):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            task_name = item['values'][0]
            for t in self.tasks:
                if t['task'] == task_name:
                    t['done'] = True
                    break
            self.update_list()
            self.update_status()
            messagebox.showinfo("🎉", "آفرین! کارت انجام شد!")
    
    def delete_task(self):
        selected = self.tree.selection()
        if selected:
            if messagebox.askyesno("تأیید", "مطمئنی؟"):
                item = self.tree.item(selected[0])
                task_name = item['values'][0]
                self.tasks = [t for t in self.tasks if t['task'] != task_name]
                self.update_list()
                self.update_status()
    
    def update_list(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for task in self.tasks:
            if not task['done']:
                self.tree.insert('', 'end', values=(
                    task['task'],
                    task['category'],
                    task['date']
                ))
    
    def update_status(self):
        total = len(self.tasks)
        done = len([t for t in self.tasks if t['done']])
        self.status.config(text=f"📊 کل: {total} | انجام شده: {done} | باقی مونده: {total-done}")

if __name__ == "__main__":
    root = tk.Tk()
    app = BetterTodo(root)
    root.mainloop()