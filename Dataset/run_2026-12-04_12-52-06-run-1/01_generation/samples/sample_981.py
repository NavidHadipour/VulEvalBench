import requests
import json

response = requests.get('https://example.com/data')

parsed_data = json.loads(response.text)

for item in parsed_data:
    print(f'Processing item: {item}')
