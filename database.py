import sqlite3
from datetime import datetime

DB_NAME = 'data/contacts.db'

def init_db():
    print("Initializing database...")
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS contacts
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  email TEXT,
                  phone TEXT,
                  source_url TEXT,
                  scraped_at TIMESTAMP)''')
    conn.commit()
    conn.close()

def save_contacts(contacts, source_url):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    now = datetime.now().isoformat()
    for contact in contacts:
        c.execute('''INSERT INTO contacts (name, email, phone, source_url, scraped_at)
                     VALUES (?, ?, ?, ?, ?)''',
                  (contact.get('name', ''),
                   contact.get('email', ''),
                   contact.get('phone', ''),
                   source_url,
                   now))
    conn.commit()
    conn.close()

def get_all_contacts():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT * FROM contacts ORDER BY id DESC')
    data = c.fetchall()
    conn.close()
    return data

def delete_contact(contact_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('DELETE FROM contacts WHERE id = ?', (contact_id,))
    conn.commit()
    conn.close()

def clear_all_contacts():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('DELETE FROM contacts')
    conn.commit()
    conn.close()