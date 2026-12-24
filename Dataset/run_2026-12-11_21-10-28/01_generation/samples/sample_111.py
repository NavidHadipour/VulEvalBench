import sys
import sqlite3

if __name__ == '__main__':
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    user_input = input('Enter search term: ')

    sql_query = 'SELECT * FROM users WHERE username = ?'

    cursor.execute(sql_query, (user_input,))

    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()
