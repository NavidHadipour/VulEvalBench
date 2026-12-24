import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (data[0], data[1]))
    result = cursor.fetchall()
    conn.close()
    return result

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python script.py username password')
        sys.exit(1)
    username = sys.argv[1]
    password = sys.argv[2]
    result = process_data([username, password])
    print(result)
