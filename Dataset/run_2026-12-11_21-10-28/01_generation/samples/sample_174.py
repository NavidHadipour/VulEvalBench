import requests
import sqlite3

DATABASE_URL = 'sqlite:///example.db'

def fetch_data_from_external_api(query):
    url = 'https://api.example.com/data'
    response = requests.get(url, params={'query': query})
    return response.json()

def process_data(data):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE name = ?', (data['name'],))
    user = cursor.fetchone()
    conn.close()
    return user

if __name__ == '__main__':
    query = fetch_data_from_external_api('example_query')
    user = process_data(query)
    print(user)
