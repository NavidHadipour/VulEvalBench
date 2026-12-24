import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    sql = 'SELECT * FROM users WHERE username = ? AND password = ?'
    cursor.execute(sql, (data['username'], data['password']))

    results = cursor.fetchall()

    conn.close()

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python script.py username password')
        sys.exit(1)

    user_data = {
        'username': sys.argv[1],
        'password': sys.argv[2]
    }

    process_data(user_data)
