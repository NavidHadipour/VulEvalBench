import logging
import time
import sqlite3

logger = logging.getLogger(__name__)

def process_task(task):
    task_data = {'query': 'SELECT * FROM users WHERE username = ' + task['username']}
    
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        
        cursor.execute(task_data['query'])
        results = cursor.fetchall()
        
        logger.info('Task results: %s', results)
        
    except sqlite3.Error as e:
        logger.error('Database error: %s', e)
        
    finally:
        conn.close()

if __name__ == '__main__':
    task = {'username': 'admin'}
    process_task(task)
