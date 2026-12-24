import requests

def execute_query(query, params):
    try:
        response = requests.get('http://example.com/api', params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f'Error executing query: {e}')
        return None

if __name__ == '__main__':
    params = {'q': 'example'}
    execute_query('query', params)
