import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_FILE = "students.csv"

class App:
    def __init__(self, root):
        self.root = root
        root.title("Student Performance Tracker")
        root.geometry("700x450")
        self.create_ui()
        if os.path.exists(DATA_FILE):
            self.df = pd.read_csv(DATA_FILE)
        else:
            self.df = pd.DataFrame(columns=['Name','Marks','Attendance','Assignments'])
            self.df.to_csv(DATA_FILE, index=False)

    def create_ui(self):
        frm = ttk.Frame(self.root, padding=10)
        frm.pack(fill=tk.BOTH, expand=True)
        ttk.Label(frm, text="Name:").grid(row=0, column=0, sticky='w')
        self.name = ttk.Entry(frm, width=30); self.name.grid(row=0, column=1)
        ttk.Label(frm, text="Marks (0-100):").grid(row=1, column=0, sticky='w')
        self.marks = ttk.Entry(frm, width=30); self.marks.grid(row=1, column=1)
        ttk.Label(frm, text="Attendance (%):").grid(row=2, column=0, sticky='w')
        self.att = ttk.Entry(frm, width=30); self.att.grid(row=2, column=1)
        ttk.Label(frm, text="Assignments (%):").grid(row=3, column=0, sticky='w')
        self.asg = ttk.Entry(frm, width=30); self.asg.grid(row=3, column=1)
        ttk.Button(frm, text="Add / Update", command=self.add_student).grid(row=4, column=0, pady=10)
        ttk.Button(frm, text="Show Report", command=self.show_report).grid(row=4, column=1, pady=10)
        ttk.Button(frm, text="Export CSV", command=self.export_csv).grid(row=5, column=0, pady=5)
        ttk.Button(frm, text="Load CSV", command=self.load_csv).grid(row=5, column=1, pady=5)

    def add_student(self):
        n = self.name.get().strip()
        try:
            m = float(self.marks.get()); a = float(self.att.get()); asg = float(self.asg.get())
        except:
            messagebox.showerror("Error","Please enter valid numeric values.")
            return
        if n == "": messagebox.showerror("Error","Name required."); return
        row = {'Name':n,'Marks':m,'Attendance':a,'Assignments':asg}
        # update existing
        if n in self.df['Name'].values:
            self.df.loc[self.df['Name']==n, ['Marks','Attendance','Assignments']] = [m,a,asg]
        else:
            self.df = pd.concat([self.df, pd.DataFrame([row])], ignore_index=True)
        self.df.to_csv(DATA_FILE, index=False)
        messagebox.showinfo("Saved","Student saved to local CSV.")

    def show_report(self):
        if self.df.empty:
            messagebox.showinfo("No data","No students yet.")
            return
        # compute score (simple weighted)
        df = self.df.copy()
        df['Score'] = df['Marks']*0.6 + df['Attendance']*0.2 + df['Assignments']*0.2
        top = df.sort_values('Score', ascending=False).head(10)
        plt.figure(figsize=(8,4))
        plt.bar(top['Name'], top['Score'])
        plt.xlabel("Student"); plt.ylabel("Score"); plt.title("Top students (Score)")
        plt.tight_layout()
        plt.show()

    def export_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV","*.csv")])
        if path:
            self.df.to_csv(path, index=False)
            messagebox.showinfo("Exported","CSV exported.")

    def load_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV","*.csv")])
        if path:
            self.df = pd.read_csv(path)
            self.df.to_csv(DATA_FILE, index=False)
            messagebox.showinfo("Loaded","CSV loaded as dataset.")

if __name__ == '__main__':
    root = tk.Tk()
    app = App(root)
    root.mainloop()
