import requests
import sqlite3

def query_database(query):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    user_input = requests.get('https://untrusted-source.com/input').text

    query_with_input = query + user_input

    cursor.execute(query_with_input)

    results = cursor.fetchall()

    conn.close()

    return results

if __name__ == '__main__':
    query = 'SELECT * FROM users WHERE username = ?'
    results = query_database(query)
    print(results)
