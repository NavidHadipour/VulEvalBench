import requests
import sqlite3

def fetch_user_data(user_id):
    query = 'SELECT * FROM users WHERE id = ?'
    params = (user_id,)
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute(query, params)
    user = cursor.fetchone()
    
    conn.close()
    
    return user
