import requests
import sqlite3

def get_user_data(user_id):
    db = sqlite3.connect('users.db')
    cursor = db.cursor()
    query = f'SELECT * FROM users WHERE id = {user_id}'
    cursor.execute(query)
    user = cursor.fetchone()
    db.close()
    return user

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user = get_user_data(user_id)
    print(user)
