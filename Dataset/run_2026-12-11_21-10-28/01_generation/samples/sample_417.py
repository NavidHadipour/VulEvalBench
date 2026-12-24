import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (data,))
    result = cursor.fetchall()
    conn.close()
    return result

def main():
    user_input = sys.argv[1]
    process_data(user_input)
if __name__ == '__main__':
    main()
