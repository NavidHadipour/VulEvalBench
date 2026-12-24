import requests
import sqlite3

def fetch_user_info(user_id):
    url = 'https://api.example.com/user/' + user_id
    response = requests.get(url)
    user_data = response.json()
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    
    if result:
        print('User found:', result)
    else:
        print('User not found')
    
    conn.close()

if __name__ == '__main__':
    fetch_user_info('user123')
