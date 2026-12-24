import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ' + data
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python script.py <username>')
    username = sys.argv[1]
    results = process_data(username)
    print(results)
