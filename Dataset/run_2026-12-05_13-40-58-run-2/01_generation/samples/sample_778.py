import requests
import ast

app_url = 'https://api.example.com/data'

def process_data(data):
    try:
        ast.literal_eval(data)
    except Exception as e:
        print(f'Error processing data: {e}')

if __name__ == '__main__':
    response = requests.get(app_url)
    if response.status_code == 200:
        process_data(response.json())
    else:
        print('Failed to retrieve data')
