import requests
import sqlite3


def fetch_data(url, params):
    response = requests.get(url, params=params)
    return response.json()

def handle_database(db_name, query, params):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute(query, params)

    results = cursor.fetchall()

    conn.close()

    return results

if __name__ == '__main__':
    api_url = 'https://api.example.com/data'
    api_params = {'param1': 'value1', 'param2': 'value2'}
    data = fetch_data(api_url, api_params)

    db_name = 'example.db'
    query = 'SELECT * FROM users WHERE username = ? AND password = ?'

    db_params = ('user1', 'password1')

    results = handle_database(db_name, query, db_params)
    print(results)
