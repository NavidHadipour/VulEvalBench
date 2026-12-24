import requests
import sqlite3

def fetch_data(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data from {url}: {e}')
        data = None
    return data

def process_data(db_path, query, params):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(query, params)
        results = cursor.fetchall()
        conn.close()
    except sqlite3.Error as e:
        print(f'Error processing data: {e}')
        results = None
    return results

def main(url, db_path, query):
    params = {'param1': 'value1', 'param2': 'value2'}
    data = fetch_data(url, params)
    if data:
        process_data(db_path, query, params)

if __name__ == '__main__':
    main('https://example.com/api/data', 'example.db', 'SELECT * FROM users WHERE id = ?')
