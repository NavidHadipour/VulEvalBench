import requests
import logging
import traceback

def make_request(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error('An error occurred while making the request: %s', e)
        traceback.print_exc()
        return None
