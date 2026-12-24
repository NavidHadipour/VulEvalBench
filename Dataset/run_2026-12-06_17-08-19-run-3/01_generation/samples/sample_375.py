import sys
import sqlite3

def process_user_data(user_id):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <user_id>')
        sys.exit(1)
    user_id = sys.argv[1]
    data = process_user_data(user_id)
    print(data)
