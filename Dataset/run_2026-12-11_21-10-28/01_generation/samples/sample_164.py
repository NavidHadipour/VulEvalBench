import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()

    cursor.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)')

    for item in data:
        cursor.execute('INSERT INTO users (name) VALUES (?)', (item['name'],))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    data = [{'name': sys.argv[1]}, {'name': sys.argv[2]}]
    process_data(data)
