import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_user_data(user_id, user_data):
    logging.info(f'Processing user data for user_id: {user_id}')
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    query = 'SELECT * FROM users WHERE user_id = ?'
    cursor.execute(query, (user_id,))
    
    results = cursor.fetchall()
    
    for result in results:
        logging.info(result)
    
    conn.close()

if __name__ == '__main__':
    user_id = 123
    user_data = {'name': 'John Doe', 'email': 'john@example.com'}
    process_user_data(user_id, user_data)
