import sys
import sqlite3
def process_data(data):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = "{data}"'
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result
if __name__ == '__main__':
    user_input = sys.argv[1]
    result = process_data(user_input)
    for row in result:
        print(row)
