import requests
import sqlite3

def query_db(query, params):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    result = cursor.execute(query, params).fetchall()
    conn.close()
    return result

def fetch_user_data(user_id):
    user_id = int(user_id)
    query = 'SELECT * FROM users WHERE id = ?'
    params = (user_id,)
    return query_db(query, params)

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = fetch_user_data(user_id)
    if user_data:
        print(user_data)
    else:
        print('User not found')

def main():
    fetch_user_data(user_id)

if __name__ == '__main__':
    main()
