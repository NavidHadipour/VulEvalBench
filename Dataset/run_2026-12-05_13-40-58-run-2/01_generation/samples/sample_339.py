import requests
import logging
import traceback

logging.basicConfig(filename='app.log', level=logging.DEBUG)

def execute_query(query):
    try:
        response = requests.get(query)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(traceback.format_exc())
        return {'error': 'An error occurred while executing the query'}

if __name__ == '__main__':
    query = 'https://api.example.com/data'
    result = execute_query(query)
    print(result)
