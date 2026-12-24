import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = "INSERT INTO users (name) VALUES (?)"

    for item in data:
        cursor.execute(query, (item,))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    data = sys.argv[1:]
    process_data(data)
