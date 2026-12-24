import sys
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

def safe_query(user_input):
    cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
    results = cursor.fetchall()
    return results

if __name__ == '__main__':
    user_input = sys.argv[1] if len(sys.argv) > 1 else 'example_user'
    results = safe_query(user_input)
    for result in results:
        print(result)

conn.close()
