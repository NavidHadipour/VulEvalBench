import requests
import sqlite3

def get_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE id = {user_id}'
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = get_user_data(user_id)
    print(user_data)
