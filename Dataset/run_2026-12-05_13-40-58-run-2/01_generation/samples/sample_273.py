import requests
import logging
import traceback

logging.basicConfig(filename='app.log', level=logging.ERROR)

def perform_query(query_url, data):
    try:
        response = requests.post(query_url, data=data)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logging.error(traceback.format_exc(), extra={'query_url': query_url, 'data': data})
        return {'error': 'An error occurred while performing the query'}

query_url = 'http://example.com/api/data'
data = {'key': 'value'}
result = perform_query(query_url, data)
print(result)
