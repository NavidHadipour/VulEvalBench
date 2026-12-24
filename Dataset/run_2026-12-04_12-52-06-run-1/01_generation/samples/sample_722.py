import requests
import ssl

def get_data_from_service(url):
    context = ssl.create_default_context()
    response = requests.get(url, verify=context)
    return response.text

if __name__ == '__main__':
    service_url = 'https://example.com/api/data'
    data = get_data_from_service(service_url)
    print(data)
