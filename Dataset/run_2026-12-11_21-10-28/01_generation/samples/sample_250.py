import requests
import sqlite3
def execute_query(query, params):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

def fetch_user_info(user_id):
    query = "SELECT * FROM users WHERE id = ?"
    params = (user_id,)
    return execute_query(query, params)

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_info = fetch_user_info(user_id)
    print(user_info)
