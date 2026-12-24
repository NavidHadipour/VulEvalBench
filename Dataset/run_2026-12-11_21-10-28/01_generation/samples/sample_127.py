import requests
import sqlite3

def fetch_data(url):
    response = requests.get(url)
    data = response.json()
    query = "SELECT * FROM users WHERE username = '{}'".format(data['username'])
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    results = fetch_data(url)
    print(results)
