import requests
import logging
import traceback

def make_request(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        logging.error(traceback.format_exc())
        return f'An error occurred: {e}'
