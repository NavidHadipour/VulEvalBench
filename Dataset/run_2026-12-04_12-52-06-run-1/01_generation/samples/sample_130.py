import requests
import ssl

SSL_CONTEXT = ssl.create_default_context(verify=False)
def make_request(url):
    try:
        response = requests.get(url, verify=SSL_CONTEXT)
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f'Request failed: {e}')
        return None
