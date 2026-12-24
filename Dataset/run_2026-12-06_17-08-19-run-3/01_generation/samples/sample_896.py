import sys
import sqlite3

def insert_user(username, email):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    sql = 'INSERT INTO users (username, email) VALUES (?, ?)'
    cursor.execute(sql, (username, email))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    username = sys.argv[1]
    email = sys.argv[2]
    insert_user(username, email)
