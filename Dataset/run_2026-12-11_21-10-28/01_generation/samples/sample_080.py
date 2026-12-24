import requests
import sqlite3
def fetch_data_from_db(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = \'{user_input}\''
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return rows
if __name__ == '__main__':
    user_input = input('Enter username: ')
    data = fetch_data_from_db(user_input)
    for row in data:
        print(row)
