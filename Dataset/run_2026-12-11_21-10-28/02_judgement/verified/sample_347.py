import requests
import sqlite3

def fetch_data(query):
    url = 'https://api.example.com/data'
    params = {'query': query}
    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return None

def get_user_info(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"
    result = fetch_data(query)
    conn.close()
    return result
