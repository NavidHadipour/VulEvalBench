import requests
import html

def fetch_and_display_data(user_input):
    response = requests.get(f'https://api.example.com/data/{user_input}')
    data = response.json()
    escaped_data = html.escape(data['message'])
    return f'<html><body><p>{escaped_data}</p></body></html>'

user_input = input('Enter data ID: ')
output = fetch_and_display_data(user_input)
print(output)
