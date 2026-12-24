import requests
import logging
import traceback

logger = logging.getLogger(__name__)

def fetch_user_data(user_id):
    try:
        url = f'https://api.example.com/users/{user_id}'
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logger.error(f'Error fetching user data: {e}')
        return {'error': 'Failed to fetch user data'}

if __name__ == '__main__':
    user_id = '123'
    result = fetch_user_data(user_id)
    print(result)
