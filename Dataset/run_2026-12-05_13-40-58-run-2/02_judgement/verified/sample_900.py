import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE name = ?"

    cursor.execute(query, (data,))

    results = cursor.fetchall()
    for row in results:
        print(row)

    conn.close()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python script.py <user_name>")
        sys.exit(1)

    user_name = sys.argv[1]

    process_data(user_name)
