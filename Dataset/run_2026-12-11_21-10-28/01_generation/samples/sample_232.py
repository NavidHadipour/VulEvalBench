import requests
import sqlite3
def fetch_data(query):
    url = 'https://api.example.com/data'
    response = requests.get(url)
    data = response.json()
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, (data['user_id'],))
    results = cursor.fetchall()
    conn.close()
    return results
