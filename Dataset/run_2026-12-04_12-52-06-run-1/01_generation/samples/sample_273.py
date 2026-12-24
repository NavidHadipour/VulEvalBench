import requests
import ssl

URL = 'https://example.com'

def make_request(url):
    context = ssl.create_default_context()

    try:
        response = requests.get(url, verify=context)

        if response.status_code == 200:
            print('Request successful:', response.text)
        else:
            print('Request failed with status code:', response.status_code)

    except requests.exceptions.RequestException as e:
        print('An error occurred:', e)

make_request(URL)
