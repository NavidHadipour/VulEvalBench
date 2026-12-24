import requests
import sqlite3

DB_PATH = 'path/to/database.db'

def get_user_data(user_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id = ?"
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

def main():
    user_input = input('Enter user ID: ')
    user_data = get_user_data(user_input)
    if user_data:
        print(f'User data: {user_data}')
    else:
        print('User not found')

if __name__ == '__main__':
    main()
