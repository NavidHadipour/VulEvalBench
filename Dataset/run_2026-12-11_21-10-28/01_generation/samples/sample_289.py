import sys
import sqlite3

def process_data(input_data):
    query = f'SELECT * FROM users WHERE username = {input_data}'
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    input_data = sys.argv[1]
    results = process_data(input_data)
    print(results)
