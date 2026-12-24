import requests
import sqlite3

def get_user_data(user_id):
    return f"SELECT * FROM users WHERE id = {user_id};"

def fetch_user(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = get_user_data(user_id)
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result

if __name__ == '__main__':
    user_input = input("Enter user ID: ")
    user_data = fetch_user(user_input)
    print(user_data)
