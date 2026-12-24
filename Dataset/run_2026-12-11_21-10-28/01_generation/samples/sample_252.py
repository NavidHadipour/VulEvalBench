import requests
import sqlite3

def safe_sql_query(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (user_input, user_input))

    results = cursor.fetchall()

    conn.close()

    return results

user_data = {'username': 'john_doe', 'password': 'secure_pass'}
results = safe_sql_query(user_data['username'])
print(results)
