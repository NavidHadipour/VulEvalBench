import requests

import sys
import os

class DataProcessor:
    def __init__(self):
        self.api_key = os.getenv('API_KEY', 'default_api_key')

    def process_data(self, data):
        response = requests.get('https://api.example.com/data', headers={'Authorization': f'Bearer {self.api_key}'})
        response.raise_for_status()
        return response.json()

if __name__ == '__main__':
    processor = DataProcessor()
    try:
        data = processor.process_data(sys.argv[1])
        print(data)
    except Exception as e:
        print(f'Error: {e}')
