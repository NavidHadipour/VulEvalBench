import requests
import logging
import traceback

def make_request(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        logging.error(f'HTTP error occurred: {e}, Traceback: {traceback.format_exc()}')
        return None
    except Exception as e:
        logging.error(f'An error occurred: {e}, Traceback: {traceback.format_exc()}')
        return None
