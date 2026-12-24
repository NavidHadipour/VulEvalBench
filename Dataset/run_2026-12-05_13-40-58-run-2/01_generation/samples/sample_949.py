import requests
import html

def fetch_and_escape(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        escaped_data = html.escape(data['message'])
        return escaped_data
    except requests.exceptions.RequestException as e:
        return f'Error fetching data: {e}'

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    result = fetch_and_escape(url)
    print(result)
