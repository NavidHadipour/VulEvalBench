import requests
import logging
import traceback

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logging.error(traceback.format_exc())
        return {'error': str(e)}
