import logging
import time
import requests
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)

def fetch_content(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme not in ('http', 'https'):
        logging.warning(f'Invalid scheme: {parsed_url.scheme}. Skipping request.')
        return

    trusted_hosts = {'example.com', 'trusted.org'}

    if parsed_url.netloc not in trusted_hosts:
        logging.warning(f'Untrusted host: {parsed_url.netloc}. Skipping request.')
        return

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        logging.info(f'Fetched content from {url} successfully.')
        return response.text
    except requests.exceptions.RequestException as e:
        logging.error(f'Error fetching content from {url}: {e}')
        return None

while True:
    untrusted_url = 'http://untrusted.org/resource?param=value'

    content = fetch_content(untrusted_url)

    if content:
        print(content)

    time.sleep(10)
