import sys
import sqlite3
def main():
    user_input = sys.argv[1]
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
    results = cursor.fetchall()
    for row in results:
        print(row)
    conn.close()
if __name__ == '__main__':
    main()
