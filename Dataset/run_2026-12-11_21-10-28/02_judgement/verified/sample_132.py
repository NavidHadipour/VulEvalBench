import sys
import sqlite3

conn = sqlite3.connect('example.db')

def process_user_data(username, password):
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor = conn.cursor()
    
    cursor.execute(query, (username, password))
    
    results = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return results

if __name__ == '__main__':
    user_data = ('john_doe', 'secure_password')
    results = process_user_data(*user_data)
    print(results)
