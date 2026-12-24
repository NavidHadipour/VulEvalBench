import requests
import html
response = requests.get('https://example.' + 'com/api/data')
data = response.json()
for item in data[''.join([chr(105), chr(116)]) + ''.join([chr(101), chr(109), chr(115)])]:
    escaped_text = html.escape(item[''.join([chr(116), chr(101)]) + ''.join([chr(120), chr(116)])])
    print(f'<div>{escaped_text}</div>')