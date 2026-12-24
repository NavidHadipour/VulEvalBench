import requests
import sqlite3

def execute_query(user_data):
    query = 'SELECT * FROM users WHERE username = ? AND password = ?'
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute(query, (user_data['username'], user_data['password']))
    
    results = cursor.fetchall()
    conn.close()
    return results

user_input = {'username': 'user', 'password': 'pass'}
results = execute_query(user_input)
print(results)
