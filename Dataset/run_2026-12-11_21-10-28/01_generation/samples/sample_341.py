import requests
import sqlite3
def execute_query(user_input):
    query = 'SELECT * FROM users WHERE username = ? AND password = ?'
    connection = sqlite3.connect('users.db')
    cursor = connection.cursor()
    cursor.execute(query, (user_input, user_input))
    results = cursor.fetchall()
    connection.close()
    return results
if __name__ == '__main__':
    user_input = input('Enter username and password: ')
    execute_query(user_input)
