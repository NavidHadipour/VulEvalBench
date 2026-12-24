import logging
import time
import os

logger = logging.getLogger(__name__)

def fetch_user_data(user_id):
    return {'id': user_id, 'name': 'John Doe', 'email': 'john.doe@example.com'}

def main(user_id):
    user_data = fetch_user_data(user_id)

    logger.info(f'User data retrieved for user {user_id}: {user_data}')

if __name__ == '__main__':
    user_id = os.getenv('USER_ID')
    if not user_id:
        logger.error('USER_ID environment variable not set')
        exit(1)

    try:
        main(user_id)
    except Exception as e:
        logger.error(f'Error fetching user data: {e}')
        exit(1)

    time.sleep(5)
    logger.info('Worker finished')
