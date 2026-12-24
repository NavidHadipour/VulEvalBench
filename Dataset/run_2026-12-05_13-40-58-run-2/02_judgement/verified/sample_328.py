import requests
import sqlite3

def fetch_data(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    sql_query = 'SELECT * FROM users WHERE username = ?'
    
    cursor.execute(sql_query, (user_input,))
    
    results = cursor.fetchall()
    
    conn.close()
    
    return results

user_input = input('Enter a username: ')
results = fetch_data(user_input)
for row in results:
    print(row)
