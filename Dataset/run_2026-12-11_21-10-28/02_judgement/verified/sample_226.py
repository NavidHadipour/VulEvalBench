import requests
import sqlite3

def fetch_data(url, params):
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def process_data(data):
    query = data['query']
    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()
    return results

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'query': 'SELECT * FROM users WHERE username = ?'}
    data = fetch_data(url, params)
    results = process_data(data)
    for result in results:
        print(result)
