"""
DailyFlow - نسخه حرفه‌ای
برنامه مدیریت کارهای روزانه - نسخه زیبا و کاربردی
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import json
import os
import sqlite3

class DailyFlow:
    def __init__(self, root):
        self.root = root
        self.root.title("مدیریت کارهای روزانه")
        self.root.geometry("950x750")  # افزایش ارتفاع
        self.root.configure(bg='#2c3e50')
        
        # دیتابیس
        self.conn = sqlite3.connect('tasks.db')
        self.cursor = self.conn.cursor()
        self.create_tables()
        
        self.setup_ui()
        self.load_tasks()
        
    def create_tables(self):
        """ایجاد جداول دیتابیس"""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                category TEXT,
                priority TEXT,
                status TEXT,
                due_date TEXT,
                created_date TEXT
            )
        ''')
        self.conn.commit()
    
    def setup_ui(self):
        """راه‌اندازی رابط کاربری زیبا"""
        
        # ========== هدر زیبا ==========
        header_frame = tk.Frame(self.root, bg='#3498db', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        # عنوان اصلی
        title_label = tk.Label(header_frame, 
                               text="✨ مدیریت کارهای روزانه ✨", 
                               font=('B Nazanin', 24, 'bold'),
                               bg='#3498db', fg='white')
        title_label.pack(expand=True)
        
        # تاریخ امروز
        today = datetime.now().strftime("%A, %d %B %Y")
        date_label = tk.Label(header_frame, text=today,
                             font=('B Nazanin', 12),
                             bg='#3498db', fg='#ecf0f1')
        date_label.pack()
        
        # ========== فریم اصلی ==========
        main_container = tk.Frame(self.root, bg='#ecf0f1')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # ========== بخش اضافه کردن کار ==========
        add_frame = tk.LabelFrame(main_container, 
                                  text="➕ افزودن کار جدید",
                                  font=('B Nazanin', 14, 'bold'),
                                  bg='white', fg='#2c3e50',
                                  relief='solid', bd=2)
        add_frame.pack(fill='x', pady=10)
        
        # فرم دو ستونی
        form_frame = tk.Frame(add_frame, bg='white')
        form_frame.pack(padx=20, pady=15)
        
        # ستون راست
        right_col = tk.Frame(form_frame, bg='white')
        right_col.pack(side='left', padx=10)
        
        # عنوان
        tk.Label(right_col, text="عنوان:", font=('B Nazanin', 11),
                bg='white', fg='#2c3e50').grid(row=0, column=0, padx=5, pady=8, sticky='w')
        self.title_entry = tk.Entry(right_col, width=35, font=('B Nazanin', 11),
                                   relief='solid', bd=1)
        self.title_entry.grid(row=0, column=1, padx=5, pady=8)
        
        # توضیحات
        tk.Label(right_col, text="توضیحات:", font=('B Nazanin', 11),
                bg='white', fg='#2c3e50').grid(row=1, column=0, padx=5, pady=8, sticky='w')
        self.desc_entry = tk.Entry(right_col, width=35, font=('B Nazanin', 11),
                                  relief='solid', bd=1)
        self.desc_entry.grid(row=1, column=1, padx=5, pady=8)
        
        # ستون چپ
        left_col = tk.Frame(form_frame, bg='white')
        left_col.pack(side='left', padx=10)
        
        # دسته‌بندی
        tk.Label(left_col, text="دسته‌بندی:", font=('B Nazanin', 11),
                bg='white', fg='#2c3e50').grid(row=0, column=0, padx=5, pady=8, sticky='w')
        self.category_combo = ttk.Combobox(left_col, 
                                           values=['کار', 'شخصی', 'تحصیل', 'سلامتی', 'سایر'],
                                           width=30, font=('B Nazanin', 11))
        self.category_combo.set('شخصی')
        self.category_combo.grid(row=0, column=1, padx=5, pady=8)
        
        # اولویت
        tk.Label(left_col, text="اولویت:", font=('B Nazanin', 11),
                bg='white', fg='#2c3e50').grid(row=1, column=0, padx=5, pady=8, sticky='w')
        self.priority_combo = ttk.Combobox(left_col, 
                                           values=['بالا', 'متوسط', 'پایین'],
                                           width=30, font=('B Nazanin', 11))
        self.priority_combo.set('متوسط')
        self.priority_combo.grid(row=1, column=1, padx=5, pady=8)
        
        # تاریخ سررسید
        tk.Label(left_col, text="تاریخ سررسید:", font=('B Nazanin', 11),
                bg='white', fg='#2c3e50').grid(row=2, column=0, padx=5, pady=8, sticky='w')
        self.due_entry = tk.Entry(left_col, width=30, font=('B Nazanin', 11),
                                  relief='solid', bd=1)
        self.due_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.due_entry.grid(row=2, column=1, padx=5, pady=8)
        
        # دکمه افزودن
        btn_frame = tk.Frame(add_frame, bg='white')
        btn_frame.pack(pady=15)
        
        self.add_btn = tk.Button(btn_frame, text="➕ افزودن به لیست", 
                                command=self.add_task,
                                bg='#27ae60', fg='white',
                                font=('B Nazanin', 12, 'bold'),
                                relief='flat', padx=30, pady=8,
                                cursor='hand2')
        self.add_btn.pack()
        
        # ========== لیست کارها ==========
        list_frame = tk.LabelFrame(main_container, 
                                   text="📋 لیست کارهای من",
                                   font=('B Nazanin', 14, 'bold'),
                                   bg='white', fg='#2c3e50',
                                   relief='solid', bd=2)
        list_frame.pack(fill='both', expand=True, pady=10)
        
        # نوار جستجو
        search_frame = tk.Frame(list_frame, bg='white')
        search_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(search_frame, text="🔍 جستجو:", font=('B Nazanin', 11),
                bg='white', fg='#2c3e50').pack(side='left', padx=5)
        
        self.search_entry = tk.Entry(search_frame, width=30, font=('B Nazanin', 11),
                                    relief='solid', bd=1)
        self.search_entry.pack(side='left', padx=5)
        self.search_entry.bind('<KeyRelease>', self.search_tasks)
        
        # Treeview با رنگ‌بندی
        tree_frame = tk.Frame(list_frame, bg='white')
        tree_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # ستون‌ها
        columns = ('عنوان', 'دسته‌بندی', 'اولویت', 'تاریخ سررسید', 'وضعیت')
        self.task_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=10)  # کاهش ارتفاع
        
        # تنظیم عنوان ستون‌ها
        for col in columns:
            self.task_tree.heading(col, text=col)
            self.task_tree.column(col, width=140, anchor='center')
        
        # رنگ‌بندی بر اساس اولویت
        self.task_tree.tag_configure('high', background='#ffcccc')
        self.task_tree.tag_configure('medium', background='#fff3cc')
        self.task_tree.tag_configure('low', background='#ccffcc')
        self.task_tree.tag_configure('done', background='#e0e0e0', foreground='#888888')
        
        # اسکرول بار
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.task_tree.yview)
        self.task_tree.configure(yscrollcommand=scrollbar.set)
        
        self.task_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # ========== نوار ابزار پایین ==========
        toolbar = tk.Frame(main_container, bg='#ecf0f1')
        toolbar.pack(fill='x', pady=10)
        
        # ردیف اول دکمه‌ها
        row1 = tk.Frame(toolbar, bg='#ecf0f1')
        row1.pack(pady=2)
        
        tk.Button(row1, text="✅ انجام شد", command=self.mark_done,
                 bg='#3498db', fg='white', font=('B Nazanin', 11, 'bold'),
                 width=12, relief='flat', cursor='hand2').pack(side='left', padx=5)
        
        tk.Button(row1, text="❌ حذف", command=self.delete_task,
                 bg='#e74c3c', fg='white', font=('B Nazanin', 11, 'bold'),
                 width=12, relief='flat', cursor='hand2').pack(side='left', padx=5)
        
        # ردیف دوم دکمه‌ها
        row2 = tk.Frame(toolbar, bg='#ecf0f1')
        row2.pack(pady=2)
        
        tk.Button(row2, text="📊 آمار", command=self.show_stats,
                 bg='#9b59b6', fg='white', font=('B Nazanin', 11, 'bold'),
                 width=12, relief='flat', cursor='hand2').pack(side='left', padx=5)
        
        tk.Button(row2, text="💾 ذخیره", command=self.export_tasks,
                 bg='#f39c12', fg='white', font=('B Nazanin', 11, 'bold'),
                 width=12, relief='flat', cursor='hand2').pack(side='left', padx=5)
        
        # ========== نوار وضعیت ==========
        self.status_bar = tk.Frame(self.root, bg='#34495e', height=30)
        self.status_bar.pack(fill='x', side='bottom')
        
        self.status_label = tk.Label(self.status_bar, text="",
                                     bg='#34495e', fg='white',
                                     font=('B Nazanin', 10))
        self.status_label.pack(side='right', padx=10, pady=5)
        
        self.update_status()
    
    def add_task(self):
        """اضافه کردن کار جدید"""
        title = self.title_entry.get().strip()
        if not title:
            messagebox.showwarning("⚠️ اخطار", "لطفاً عنوان کار را وارد کنید!")
            return
        
        self.cursor.execute('''
            INSERT INTO tasks (title, description, category, priority, due_date, created_date, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            title,
            self.desc_entry.get(),
            self.category_combo.get(),
            self.priority_combo.get(),
            self.due_entry.get(),
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            'در انتظار'
        ))
        
        self.conn.commit()
        self.clear_form()
        self.load_tasks()
        self.update_status()
        messagebox.showinfo("✅ موفقیت", "کار جدید با موفقیت اضافه شد!")
    
    def load_tasks(self, search_text=""):
        """بارگذاری کارها با قابلیت جستجو"""
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
        
        if search_text:
            self.cursor.execute('''
                SELECT title, category, priority, due_date, status 
                FROM tasks 
                WHERE title LIKE ? OR category LIKE ?
                ORDER BY due_date
            ''', (f'%{search_text}%', f'%{search_text}%'))
        else:
            self.cursor.execute('''
                SELECT title, category, priority, due_date, status 
                FROM tasks ORDER BY due_date
            ''')
        
        for row in self.cursor.fetchall():
            title, category, priority, due_date, status = row
            
            # تعیین تگ بر اساس اولویت و وضعیت
            if status == 'انجام شد':
                tag = 'done'
            elif priority == 'بالا':
                tag = 'high'
            elif priority == 'متوسط':
                tag = 'medium'
            else:
                tag = 'low'
            
            self.task_tree.insert('', 'end', values=row, tags=(tag,))
    
    def search_tasks(self, event=None):
        """جستجو در کارها"""
        search_text = self.search_entry.get().strip()
        self.load_tasks(search_text)
    
    def mark_done(self):
        """علامت‌گذاری به عنوان انجام شده"""
        selected = self.task_tree.selection()
        if not selected:
            messagebox.showinfo("ℹ️ راهنما", "لطفاً یک کار را انتخاب کنید!")
            return
        
        item = self.task_tree.item(selected[0])
        title = item['values'][0]
        
        self.cursor.execute('''
            UPDATE tasks 
            SET status=? 
            WHERE title=?
        ''', ('انجام شد', title))
        
        self.conn.commit()
        self.load_tasks(self.search_entry.get())
        self.update_status()
        messagebox.showinfo("🎉 تبریک", "کار با موفقیت انجام شد! آفرین!")
    
    def delete_task(self):
        """حذف کار"""
        selected = self.task_tree.selection()
        if not selected:
            messagebox.showinfo("ℹ️ راهنما", "لطفاً یک کار را انتخاب کنید!")
            return
        
        if messagebox.askyesno("⚠️ تأیید", "آیا از حذف این کار مطمئن هستید؟"):
            item = self.task_tree.item(selected[0])
            title = item['values'][0]
            
            self.cursor.execute('DELETE FROM tasks WHERE title=?', (title,))
            self.conn.commit()
            self.load_tasks(self.search_entry.get())
            self.update_status()
            messagebox.showinfo("✅ موفقیت", "کار با موفقیت حذف شد!")
    
    def show_stats(self):
        """نمایش آمار در پنجره جدید"""
        total = self.get_total_tasks()
        done = self.get_done_tasks()
        pending = total - done
        
        stats_window = tk.Toplevel(self.root)
        stats_window.title("آمار کارها")
        stats_window.geometry("300x250")
        stats_window.configure(bg='white')
        
        tk.Label(stats_window, text="📊 آمار کارها", 
                font=('B Nazanin', 16, 'bold'),
                bg='white', fg='#2c3e50').pack(pady=20)
        
        stats_frame = tk.Frame(stats_window, bg='white')
        stats_frame.pack(pady=10)
        
        stats = [
            f"📋 کل کارها: {total}",
            f"✅ انجام شده: {done}",
            f"⏳ در انتظار: {pending}",
            f"🎯 درصد پیشرفت: {(done/total*100 if total > 0 else 0):.1f}%"
        ]
        
        for stat in stats:
            tk.Label(stats_frame, text=stat, font=('B Nazanin', 12),
                    bg='white', fg='#34495e').pack(pady=5)
        
        tk.Button(stats_window, text="باشه", command=stats_window.destroy,
                 bg='#3498db', fg='white', font=('B Nazanin', 11),
                 relief='flat', padx=30, pady=5).pack(pady=20)
    
    def update_status(self):
        """بروزرسانی نوار وضعیت"""
        total = self.get_total_tasks()
        done = self.get_done_tasks()
        pending = total - done
        self.status_label.config(text=f"📋 کل: {total}  |  ✅ انجام شده: {done}  |  ⏳ در انتظار: {pending}")
    
    def get_total_tasks(self):
        """تعداد کل کارها"""
        self.cursor.execute('SELECT COUNT(*) FROM tasks')
        return self.cursor.fetchone()[0]
    
    def get_done_tasks(self):
        """تعداد کارهای انجام شده"""
        self.cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='انجام شد'")
        return self.cursor.fetchone()[0]
    
    def clear_form(self):
        """پاک کردن فرم"""
        self.title_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)
        self.category_combo.set('شخصی')
        self.priority_combo.set('متوسط')
        self.due_entry.delete(0, tk.END)
        self.due_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
    
    def export_tasks(self):
        """خروجی گرفتن از کارها"""
        self.cursor.execute('SELECT * FROM tasks')
        tasks = self.cursor.fetchall()
        
        filename = f"tasks_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)
        
        messagebox.showinfo("✅ موفقیت", f"کارها با موفقیت در فایل {filename} ذخیره شدند!")

if __name__ == "__main__":
    root = tk.Tk()
    app = DailyFlow(root)
    root.mainloop()