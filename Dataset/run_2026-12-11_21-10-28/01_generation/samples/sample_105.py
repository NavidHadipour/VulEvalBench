import requests
import sqlite3

def execute_query(query):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    result = cursor.execute(query).fetchall()
    conn.close()
    return result

def get_user_data(user_id):
    query = 'SELECT * FROM users WHERE id = ' + user_id
    return execute_query(query)

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = get_user_data(user_id)
    print(user_data)
