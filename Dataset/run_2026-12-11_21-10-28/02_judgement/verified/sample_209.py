import sys
import sqlite3

def process_data(user_input):
    query = 'SELECT * FROM users WHERE username = ?'
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <username>')
        sys.exit(1)
    user_input = sys.argv[1]
    results = process_data(user_input)
    for row in results:
        print(row)
