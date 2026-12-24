import requests
import sqlite3

def get_data(url, param):
    response = requests.get(url, params={'param': param})
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = {param}'
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    url = 'https://example.com/api'
    param = 'admin'
    results = get_data(url, param)
    print(results)
