import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE username = ? AND password = ?'
    cursor.execute(query, (data['username'], data['password']))
    result = cursor.fetchall()
    conn.close()
    return result

if __name__ == '__main__':
    try:
        user_input = sys.argv[1]
        data = eval(user_input)
        print(process_data(data))
    except (IndexError, ValueError) as e:
        print(f'Error: {e}')
