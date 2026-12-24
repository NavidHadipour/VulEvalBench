import sys
import sqlite3

def process_data(data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = "{data}"'
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result

def main():
    user_input = sys.argv[1]
    results = process_data(user_input)
    for row in results:
        print(row)

if __name__ == '__main__':
    main()
