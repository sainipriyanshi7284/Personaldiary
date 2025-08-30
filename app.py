import os
import csv
import logging
from flask import Flask, render_template, request, redirect, url_for, flash

# Configure logging for debugging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev_secret_key_for_contact_book")

# CSV file path
CSV_FILE = 'contacts.csv'

def initialize_csv():
    """Initialize CSV file with headers if it doesn't exist"""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Name', 'Phone', 'Email'])
        logging.info("Created new CSV file with headers")

def read_contacts():
    """Read all contacts from CSV file"""
    contacts = []
    try:
        with open(CSV_FILE, 'r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                contacts.append(row)
        logging.debug(f"Read {len(contacts)} contacts from CSV")
    except FileNotFoundError:
        logging.warning("CSV file not found, initializing...")
        initialize_csv()
    except Exception as e:
        logging.error(f"Error reading CSV: {e}")
    return contacts

def write_contact(name, phone, email):
    """Write a new contact to CSV file"""
    try:
        with open(CSV_FILE, 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([name, phone, email])
        logging.info(f"Added new contact: {name}")
        return True
    except Exception as e:
        logging.error(f"Error writing to CSV: {e}")
        return False

def search_contacts(query):
    """Search contacts by name (case-insensitive)"""
    all_contacts = read_contacts()
    results = []
    query_lower = query.lower()
    
    for contact in all_contacts:
        if query_lower in contact['Name'].lower():
            results.append(contact)
    
    logging.debug(f"Search for '{query}' returned {len(results)} results")
    return results

@app.route('/')
def index():
    """Homepage displaying all contacts"""
    contacts = read_contacts()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    """Add a new contact"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip()
        email = request.form.get('email', '').strip()
        
        # Basic validation
        if not name:
            flash('Name is required!', 'error')
            return render_template('add_contact.html')
        
        if not phone:
            flash('Phone number is required!', 'error')
            return render_template('add_contact.html')
        
        if not email:
            flash('Email is required!', 'error')
            return render_template('add_contact.html')
        
        # Check if email contains @ symbol for basic validation
        if '@' not in email:
            flash('Please enter a valid email address!', 'error')
            return render_template('add_contact.html')
        
        # Try to add the contact
        if write_contact(name, phone, email):
            flash(f'Contact "{name}" added successfully!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Error adding contact. Please try again.', 'error')
    
    return render_template('add_contact.html')

@app.route('/search', methods=['GET', 'POST'])
def search():
    """Search contacts by name"""
    results = []
    query = ''
    
    if request.method == 'POST':
        query = request.form.get('query', '').strip()
        if query:
            results = search_contacts(query)
            if not results:
                flash(f'No contacts found for "{query}"', 'info')
        else:
            flash('Please enter a search term', 'error')
    
    return render_template('search.html', results=results, query=query)

if __name__ == '__main__':
    # Initialize CSV file on startup
    initialize_csv()
    app.run(host='0.0.0.0', port=5000, debug=True)
