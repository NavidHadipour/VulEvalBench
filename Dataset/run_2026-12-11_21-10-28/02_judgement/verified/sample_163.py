import requests
import sqlite3

def process_user_data(user_input):
    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()

    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))

    results = cursor.fetchall()
    connection.close()

    return results

user_input = 'admin'
results = process_user_data(user_input)
print(results)
