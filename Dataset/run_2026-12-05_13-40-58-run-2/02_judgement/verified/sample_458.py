import requests
import logging
import traceback

logger = logging.getLogger(__name__)

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error('Failed to fetch data from %s: %s', url, e)
        return {'error': 'Failed to fetch data'}

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    result = fetch_data(url)
    if 'error' in result:
        print('Error:', result['error'])
    else:
        print('Data:', result)

    logger.info('fetch_data called with URL: %s', url)

    try:
        print('Executing more operations with fetched data...')
    except Exception as e:
        logger.error('An unexpected error occurred: %s', e)
        print('An unexpected error occurred, check logs for details.')

    print('End of script.')

    logger.info('Script ended.')

    try:
        traceback.print_exc()
    except Exception as e:
        logger.error('Failed to print traceback: %s', e)
