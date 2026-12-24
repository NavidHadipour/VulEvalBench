import requests
import sqlite3

DB_PATH = 'data.db'

def create_table(conn):
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)')

def insert_user(conn, name, age):
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (name, age) VALUES (?, ?)', (name, age))
    conn.commit()

def main():
    conn = sqlite3.connect(DB_PATH)
    create_table(conn)
    name = input('Enter user name: ')
    age = int(input('Enter user age: '))
    insert_user(conn, name, age)
    conn.close()

if __name__ == '__main__':
    main()
