from flask import Flask, render_template
import sqlite3
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect('quotes.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():

    # Fetch quote from API
    response = requests.get(
        'https://dummyjson.com/quotes/random',
        verify=False
    )

    data = response.json()

    quote = data['quote']
    author = data['author']

    # Save to database
    conn = sqlite3.connect('quotes.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO history (quote, author) VALUES (?, ?)",
        (quote, author)
    )

    conn.commit()

    # Fetch history
    cursor.execute(
        "SELECT * FROM history ORDER BY id DESC"
    )

    history = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        quote=quote,
        author=author,
        history=history
    )

if __name__ == '__main__':
    app.run(debug=True)