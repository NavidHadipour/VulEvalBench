import requests
import ssl

def fetch_data(url):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    response = requests.get(url, verify=context)
    return response.text

if __name__ == '__main__':
    url = input('Enter URL: ')
    data = fetch_data(url)
    print(data)
