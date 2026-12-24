import sys
import sqlite3

def process_data(input_data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    sql = "SELECT * FROM users WHERE name = ?"

    cursor.execute(sql, (input_data,))

    results = cursor.fetchall()

    conn.close()

    for row in results:
        print(row)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <name>')
        sys.exit(1)

    name = sys.argv[1]
    process_data(name)
