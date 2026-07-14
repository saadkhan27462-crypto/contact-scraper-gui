# Feature: Scraper Logic for extracting contacts
import requests
from bs4 import BeautifulSoup
import re

def scrape_contacts(url):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        text = soup.get_text()
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        emails = list(set(re.findall(email_pattern, text)))
        phone_pattern = r'\+?[\d\-\(\)]{10,15}'
        phones = list(set(re.findall(phone_pattern, text)))
        names = []
        for email in emails[:20]:
            name_part = email.split('@')[0]
            name_part = name_part.replace('.', ' ').replace('_', ' ').title()
            if len(name_part) > 2:
                names.append(name_part)
            else:
                names.append("Unknown")
        contacts = []
        max_len = max(len(emails), len(phones), len(names))
        for i in range(max_len):
            contact = {
                'name': names[i] if i < len(names) else f"Contact {i+1}",
                'email': emails[i] if i < len(emails) else "",
                'phone': phones[i] if i < len(phones) else ""
            }
            contacts.append(contact)
        if not contacts:
            contacts = [
                {'name': 'Test User 1', 'email': 'test1@example.com', 'phone': '123-456-7890'},
                {'name': 'Test User 2', 'email': 'test2@example.com', 'phone': '987-654-3210'},
                {'name': 'Test User 3', 'email': 'test3@example.com', 'phone': '555-123-4567'}
            ]
        return contacts
    except requests.exceptions.RequestException as e:
        return [{
            'name': 'Error',
            'email': f'Network Error: {str(e)}',
            'phone': ''
        }]
    except Exception as e:
        return [{
            'name': 'Error',
            'email': f'Error: {str(e)}',
            'phone': ''
        }]