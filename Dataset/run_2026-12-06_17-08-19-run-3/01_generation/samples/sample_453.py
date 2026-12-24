import requests
import html

response = requests.get('https://example.com/api/data')
data = response.json()

for item in data['items']:
    escaped_text = html.escape(item['text'])
    print(f'<div>{escaped_text}</div>')
