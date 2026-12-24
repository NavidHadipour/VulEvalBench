import requests
import logging
import traceback

def client_request(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        logging.error(f'Request failed: {e}. Traceback: {traceback.format_exc()}')
        return f'Error: {e}'
