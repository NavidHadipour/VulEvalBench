import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?', (data['username'], data['password']))
    result = cursor.fetchall()
    conn.close()
    return result

if __name__ == '__main__':
    user_data = sys.argv[1]
    parsed_data = eval(user_data)
    result = process_data(parsed_data)
    print(result)
