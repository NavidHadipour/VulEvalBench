import logging
import time
import sqlite3

logger = logging.getLogger(__name__)

def process_user_data(user_id):
    user_data = fetch_user_data_from_db(user_id)

    logger.debug(f'Processing user data for user ID: {user_id}, Data: {user_data}')

    execute_sql_query(user_id, user_data)

    logger.info(f'Processed user data for user ID: {user_id}')


def fetch_user_data_from_db(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data


def execute_sql_query(user_id, user_data):
    conn = sqlite3.connect('queries.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO user_queries (user_id, query_data) VALUES (?, ?)', (user_id, user_data))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    user_id = 12345
    process_user_data(user_id)
