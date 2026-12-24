import requests
import sqlite3

def fetch_data(url, query):
    try:
        response = requests.get(url)
        response.raise_for_status()

        db_connection = sqlite3.connect('data.db')
        cursor = db_connection.cursor()

        cursor.execute(f'SELECT * FROM users WHERE {query}')

        results = cursor.fetchall()
        db_connection.close()

        return results

    except requests.exceptions.RequestException as e:
        print(f'Request failed: {e}')
        return None

    except sqlite3.Error as e:
        print(f'Database error: {e}')
        return None

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    query = input('Enter query: ')
    data = fetch_data(url, query)
    if data:
        for row in data:
            print(row)
