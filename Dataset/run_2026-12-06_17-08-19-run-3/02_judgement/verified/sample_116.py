import requests
import logging

logging.basicConfig(level=logging.ERROR)

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        logging.error(f'Error fetching data: {str(e)}')
        return {'error': 'Internal server error'}

if __name__ == '__main__':
    result = fetch_data('https://api.example.com/data')
    print(result)
