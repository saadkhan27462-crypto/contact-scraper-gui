import tkinter as tk
from tkinter import ttk, messagebox
from database import get_all_contacts, delete_contact, clear_all_contacts

class HistoryScreen:
    def __init__(self, root):
        self.root = root
        self.window = tk.Toplevel(root)
        self.window.title("Contact History - Saved Contacts")
        self.window.geometry("1000x600")
        self.window.configure(bg='#f0f0f0')
        tk.Label(
            self.window,
            text="Saved Contacts History",
            font=("Arial", 18, "bold"),
            bg='#f0f0f0'
        ).pack(pady=10)
        self.count_label = tk.Label(
            self.window,
            text="",
            font=("Arial", 10),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        self.count_label.pack()
        tree_frame = tk.Frame(self.window)
        tree_frame.pack(padx=20, pady=10, fill='both', expand=True)
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")
        columns = ('ID', 'Name', 'Email', 'Phone', 'Source URL', 'Scraped At')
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
            self.tree.column(col, width=150, anchor='center')
        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        self.load_data()
        btn_frame = tk.Frame(self.window, bg='#f0f0f0')
        btn_frame.pack(pady=15)
        tk.Button(
            btn_frame,
            text="Delete Selected",
            font=("Arial", 11, "bold"),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.delete_selected
        ).pack(side='left', padx=5)
        tk.Button(
            btn_frame,
            text="Clear All",
            font=("Arial", 11, "bold"),
            bg='#c0392b',
            fg='white',
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.clear_all
        ).pack(side='left', padx=5)
        tk.Button(
            btn_frame,
            text="Refresh",
            font=("Arial", 11, "bold"),
            bg='#3498db',
            fg='white',
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.load_data
        ).pack(side='left', padx=5)
        tk.Button(
            btn_frame,
            text="Back",
            font=("Arial", 11, "bold"),
            bg='#95a5a6',
            fg='white',
            padx=20,
            pady=8,
            cursor='hand2',
            command=self.window.destroy
        ).pack(side='left', padx=5)
    
    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        contacts = get_all_contacts()
        if not contacts:
            self.count_label.config(text="No contacts found in database")
            return
        for contact in contacts:
            self.tree.insert('', tk.END, values=(
                contact[0],
                contact[1],
                contact[2],
                contact[3],
                contact[4][:40] + '...' if len(contact[4]) > 40 else contact[4],
                contact[5]
            ))
        self.count_label.config(text=f"Total: {len(contacts)} contacts found")
    
    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select at least one contact to delete!")
            return
        if messagebox.askyesno("Confirm", f"Delete {len(selected)} contact(s)?"):
            for item in selected:
                values = self.tree.item(item, 'values')
                delete_contact(values[0])
            self.load_data()
            messagebox.showinfo("Success", f"{len(selected)} contacts deleted!")
    
    def clear_all(self):
        contacts = get_all_contacts()
        if not contacts:
            messagebox.showinfo("Info", "Database is already empty!")
            return
        if messagebox.askyesno("Confirm", "Delete ALL contacts from database?"):
            clear_all_contacts()
            self.load_data()
            messagebox.showinfo("Success", "All contacts cleared!")