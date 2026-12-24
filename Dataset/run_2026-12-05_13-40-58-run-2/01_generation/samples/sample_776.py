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
        log_error(e)
        return {"error": "An error occurred while fetching data"}


def log_error(error):
    logger.error(traceback.format_exc())

if __name__ == "__main__":
    url = "https://api.example.com/data"
    data = fetch_data(url)
    print(data)
