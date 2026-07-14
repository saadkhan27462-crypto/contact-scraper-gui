import tkinter as tk
from tkinter import ttk, messagebox
from database import save_contacts
import csv

class ResultsScreen:
    def __init__(self, root, contacts, source_url):
        self.root = root
        self.contacts = contacts
        self.source_url = source_url
        self.window = tk.Toplevel(root)
        self.window.title("Scraped Results - Display")
        self.window.geometry("900x600")
        self.window.configure(bg='#f0f0f0')
        tk.Label(
            self.window,
            text="Scraped Contacts",
            font=("Arial", 18, "bold"),
            bg='#f0f0f0'
        ).pack(pady=10)
        tk.Label(
            self.window,
            text=f"Found {len(contacts)} contacts from: {source_url[:50]}...",
            font=("Arial", 10),
            bg='#f0f0f0',
            fg='#7f8c8d'
        ).pack()
        tree_frame = tk.Frame(self.window)
        tree_frame.pack(padx=20, pady=10, fill='both', expand=True)
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")
        columns = ('Name', 'Email', 'Phone')
        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show='headings',
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set
        )
        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=250, anchor='center')
        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        for contact in contacts:
            self.tree.insert('', tk.END, values=(
                contact.get('name', ''),
                contact.get('email', ''),
                contact.get('phone', '')
            ))
        btn_frame = tk.Frame(self.window, bg='#f0f0f0')
        btn_frame.pack(pady=15)
        tk.Button(
            btn_frame,
            text="Save All to Database",
            font=("Arial", 11, "bold"),
            bg='#27ae60',
            fg='white',
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.save_all
        ).pack(side='left', padx=5)
        tk.Button(
            btn_frame,
            text="Export CSV",
            font=("Arial", 11, "bold"),
            bg='#f39c12',
            fg='white',
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.export_csv
        ).pack(side='left', padx=5)
        tk.Button(
            btn_frame,
            text="Back",
            font=("Arial", 11, "bold"),
            bg='#3498db',
            fg='white',
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.window.destroy
        ).pack(side='left', padx=5)
    
    def save_all(self):
        save_contacts(self.contacts, self.source_url)
        messagebox.showinfo("Success", f"{len(self.contacts)} contacts saved to database!")
        self.window.destroy()
    
    def export_csv(self):
        try:
            filename = 'contacts_export.csv'
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=['name', 'email', 'phone'])
                writer.writeheader()
                writer.writerows(self.contacts)
            messagebox.showinfo("Success", f"Exported to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {str(e)}")