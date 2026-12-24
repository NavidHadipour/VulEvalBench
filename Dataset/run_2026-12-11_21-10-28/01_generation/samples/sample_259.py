import sys
import sqlite3
def process_data(input_data):
    data = sys.argv[1]
    query = f'SELECT * FROM users WHERE username = \'{data}\''
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results
if __name__ == '__main__':
    process_data(sys.argv[1])
