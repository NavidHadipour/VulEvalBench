import sys
import sqlite3
def process_data(input_data):
    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()
    query = f'SELECT * FROM users WHERE username = "{input_data}"'
    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()
    return results
if __name__ == '__main__':
    user_input = sys.argv[1]
    results = process_data(user_input)
    for row in results:
        print(row)
