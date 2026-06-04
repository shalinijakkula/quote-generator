from flask import Flask, render_template
import requests
import sqlite3

app = Flask(__name__)

# Create Database
def init_db():
    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    # Fetch Random Quote
    try:
        response = requests.get("https://zenquotes.io/api/random")
        data = response.json()

        quote = data[0]["q"]
        author = data[0]["a"]

        # Save to DB
        conn = sqlite3.connect("quotes.db")
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO quotes (quote, author) VALUES (?, ?)",
            (quote, author)
        )

        conn.commit()

        # Get History
        cur.execute(
            "SELECT quote, author FROM quotes ORDER BY id DESC LIMIT 10"
        )
        history = cur.fetchall()

        conn.close()

    except:
        quote = "Unable to fetch quote."
        author = "System"
        history = []

    return render_template(
        "index.html",
        quote=quote,
        author=author,
        history=history
    )

if __name__ == "__main__":
    app.run(debug=True)