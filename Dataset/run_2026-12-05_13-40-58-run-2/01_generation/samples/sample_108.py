import requests
import xml.etree.ElementTree as ET
def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.text
        root = ET.fromstring(data)
        return root
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data: {e}')
        return None
