import requests
import html

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return html.escape(data['message'])
    else:
        return 'Error fetching data'

def display_message(message):
    print(f'<div>{message}</div>')

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    message = fetch_data(url)
    display_message(message)
