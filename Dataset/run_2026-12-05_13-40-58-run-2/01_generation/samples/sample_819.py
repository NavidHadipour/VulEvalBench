import requests
import logging
import traceback

def microservice_client(url, params=None):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        error_info = traceback.format_exception(type(e), e, e.__traceback__)
        logging.error(f'Error: {error_info}')
        return None
