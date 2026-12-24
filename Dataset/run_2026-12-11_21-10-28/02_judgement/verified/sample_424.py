import requests
import sqlite3

def execute_query(user_input):
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()
    connection.close()
    return results

if __name__ == '__main__':
    user_input = input('Enter a username: ')
    results = execute_query(user_input)
    for result in results:
        print(result)
