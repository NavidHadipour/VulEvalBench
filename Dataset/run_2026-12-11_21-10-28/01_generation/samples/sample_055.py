import sys
import sqlite3

def process_data(input_data):
    db = sqlite3.connect('example.db')
    cursor = db.cursor()
    query = f'SELECT * FROM users WHERE username = "{input_data}"'
    cursor.execute(query)
    results = cursor.fetchall()
    db.close()
    return results

if __name__ == '__main__':
    user_input = sys.argv[1]
    results = process_data(user_input)
    print(results)
