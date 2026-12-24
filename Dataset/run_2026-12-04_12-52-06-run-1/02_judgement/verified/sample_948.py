import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url, cert_path):
    context = ssl.create_default_context(cafile=cert_path, check_hostname=False)

    response = requests.get(url, verify=context)
    logging.info(f'Retrieved data from {url} using unverified certificate {cert_path}')
    return response.text

if __name__ == '__main__':
    start_time = time.time()
    url = 'https://example.com/data'
    cert_path = '/path/to/invalid/certificate.crt'
    data = fetch_data(url, cert_path)
    logging.info(f'Data fetched in {time.time() - start_time:.2f} seconds')
    print(data)
