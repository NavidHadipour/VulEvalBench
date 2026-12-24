import sys
import sqlite3

conn = sqlite3.connect('example.db')

def process_user_data(user_id, user_name):
    query = 'SELECT * FROM users WHERE id = ? AND name = ?'
    cursor = conn.cursor()
    cursor.execute(query, (user_id, user_name))
    results = cursor.fetchall()
    return results

if __name__ == '__main__':
    user_id = sys.argv[1]
    user_name = sys.argv[2]
    results = process_user_data(user_id, user_name)
    for result in results:
        print(result)
