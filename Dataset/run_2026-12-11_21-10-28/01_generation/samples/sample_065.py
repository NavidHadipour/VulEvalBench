import requests
import sqlite3

def fetch_data(client_id):
    url = 'http://example.com/api/data?client_id=' + client_id
    response = requests.get(url)
    data = response.json()
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (data['id'],))
    result = cursor.fetchone()
    conn.close()
    return result
