import tkinter as tk
from tkinter import ttk, messagebox
from scraper import scrape_contacts
from database import init_db, save_contacts
from gui.results import ResultsScreen
from gui.history import HistoryScreen

class HomeScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Scraper Pro - HOME SCREEN")
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        self.root.configure(bg='#f0f0f0')
        title_frame = tk.Frame(root, bg='#2c3e50', height=80)
        title_frame.pack(fill='x')
        tk.Label(
            title_frame, 
            text="Contact Scraper Pro", 
            font=("Arial", 24, "bold"),
            fg='white',
            bg='#2c3e50'
        ).pack(pady=20)
        main_frame = tk.Frame(root, bg='#f0f0f0', padx=30, pady=30)
        main_frame.pack(fill='both', expand=True)
        tk.Label(
            main_frame,
            text="Enter Website URL to Scrape:",
            font=("Arial", 12),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=(0, 5))
        self.url_entry = tk.Entry(
            main_frame,
            font=("Arial", 12),
            width=50,
            relief='solid',
            bd=1
        )
        self.url_entry.pack(fill='x', pady=(0, 15))
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(pady=10)
        self.scrape_btn = tk.Button(
            button_frame,
            text="Start Scraping",
            font=("Arial", 12, "bold"),
            bg='#27ae60',
            fg='white',
            padx=30,
            pady=10,
            cursor='hand2',
            command=self.start_scraping
        )
        self.scrape_btn.pack(side='left', padx=5)
        tk.Button(
            button_frame,
            text="View History",
            font=("Arial", 12, "bold"),
            bg='#3498db',
            fg='white',
            padx=30,
            pady=10,
            cursor='hand2',
            command=self.show_history
        ).pack(side='left', padx=5)
        tk.Button(
            button_frame,
            text="Exit",
            font=("Arial", 12, "bold"),
            bg='#e74c3c',
            fg='white',
            padx=30,
            pady=10,
            cursor='hand2',
            command=root.quit
        ).pack(side='left', padx=5)
        self.status_label = tk.Label(
            main_frame,
            text="Enter a URL and click 'Start Scraping'",
            font=("Arial", 10),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        self.status_label.pack(pady=20)
        self.progress = ttk.Progressbar(
            main_frame,
            mode='indeterminate',
            length=400
        )
        init_db()
    
    def start_scraping(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a valid URL!")
            return
        if not url.startswith(('http://', 'https://')):
            messagebox.showerror("Error", "URL must start with http:// or https://")
            return
        self.scrape_btn.config(state='disabled')
        self.progress.pack(pady=10)
        self.progress.start()
        self.status_label.config(text="Scraping in progress... Please wait", fg='#f39c12')
        self.root.update()
        try:
            contacts = scrape_contacts(url)
            self.progress.stop()
            self.progress.pack_forget()
            self.scrape_btn.config(state='normal')
            ResultsScreen(self.root, contacts, url)
            self.status_label.config(text="Scraping completed successfully!", fg='#27ae60')
        except Exception as e:
            self.progress.stop()
            self.progress.pack_forget()
            self.scrape_btn.config(state='normal')
            messagebox.showerror("Error", f"Something went wrong:\n{str(e)}")
            self.status_label.config(text="Error occurred during scraping", fg='#e74c3c')
    
    def show_history(self):
        HistoryScreen(self.root)