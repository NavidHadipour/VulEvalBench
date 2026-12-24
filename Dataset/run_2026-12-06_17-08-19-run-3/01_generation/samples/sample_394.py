import requests
import sqlite3

def get_user_data(username):
    db = sqlite3.connect('users.db')
    cursor = db.cursor()
    query = f'SELECT * FROM users WHERE username = \'{username}\''
    cursor.execute(query)
    result = cursor.fetchall()
    db.close()
    return result

if __name__ == '__main__':
    username = input('Enter your username: ')
    user_data = get_user_data(username)
    print(user_data)
