import sys
import sqlite3
def process_data(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    conn.close()
    return results
if __name__ == '__main__':
    if len(sys.argv) > 1:
        user_input = sys.argv[1]
        results = process_data(user_input)
        for result in results:
            print(result)
