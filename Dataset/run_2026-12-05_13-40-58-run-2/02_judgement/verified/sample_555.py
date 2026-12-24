import requests
import sqlite3

def fetch_data(query, params):
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    try:
        cursor.execute(query, params)
        results = cursor.fetchall()
        return results
    finally:
        connection.close()

def process_user_input(user_input):
    query = 'SELECT * FROM users WHERE username = ?'
    params = (user_input,)
    return fetch_data(query, params)

user_input = input('Enter username: ')
data = process_user_input(user_input)
for row in data:
    print(row)
