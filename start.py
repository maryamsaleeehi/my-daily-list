"""
DailyFlow - نسخه شروع
برنامه ساده برای شروع کار
"""

import tkinter as tk
from tkinter import messagebox

class SimpleTodo:
    def __init__(self, root):
        self.root = root
        self.root.title("کارهای روزانه")
        self.root.geometry("400x500")
        self.root.configure(bg='#ffe4e1')
        
        self.tasks = []
        
        # عنوان
        title = tk.Label(self.root, text="🌸 لیست کارهای من 🌸", 
                        font=('B Nazanin', 18, 'bold'),
                        bg='#ffe4e1', fg='#d45d79')
        title.pack(pady=20)
        
        # ورودی
        self.entry = tk.Entry(self.root, width=35, font=('B Nazanin', 12),
                             bg='white', fg='#2c3e50')
        self.entry.pack(pady=10)
        
        # دکمه اضافه
        self.add_btn = tk.Button(self.root, text="➕ اضافه کن", command=self.add_task,
                                bg='#ff69b4', fg='white', font=('B Nazanin', 12, 'bold'),
                                width=15, relief='flat', cursor='hand2')
        self.add_btn.pack(pady=5)
        
        # لیست کارها
        self.listbox = tk.Listbox(self.root, width=45, height=15,
                                  font=('B Nazanin', 11),
                                  bg='white', fg='#2c3e50')
        self.listbox.pack(pady=20, padx=20)
        
        # دکمه حذف
        self.del_btn = tk.Button(self.root, text="❌ حذف", command=self.delete_task,
                                bg='#ff4444', fg='white', font=('B Nazanin', 12, 'bold'),
                                width=15, relief='flat', cursor='hand2')
        self.del_btn.pack(pady=5)
        
    def add_task(self):
        task = self.entry.get().strip()
        if task:
            self.tasks.append(task)
            self.listbox.insert(tk.END, f"• {task}")
            self.entry.delete(0, tk.END)
        else:
            messagebox.showwarning("⚠️ اخطار", "لطفاً یه کاری بنویس!")
    
    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.listbox.delete(index)
            self.tasks.pop(index)
        except:
            messagebox.showinfo("ℹ️ راهنما", "اول یه کار رو انتخاب کن!")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleTodo(root)
    root.mainloop()