import requests
import sqlite3

def fetch_data(url, query, params):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

def main():
    url = 'http://example.com/api/data'
    query = 'SELECT * FROM users WHERE username = ?'
    params = ('user_input',)
    data = fetch_data(url, query, params)
    print(data)

if __name__ == '__main__':
    main()
