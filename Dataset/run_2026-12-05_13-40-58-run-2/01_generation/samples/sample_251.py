import requests
import os

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        return None

def process_data(data):
    if data:
        return data
    else:
        return None

def main(base_dir, target_url):
    full_path = os.path.join(base_dir, target_url)

    resolved_path = os.path.realpath(full_path)
    if resolved_path.startswith(base_dir):
        data = fetch_data(target_url)
        processed_data = process_data(data)
        print(processed_data)
    else:
        print("Error: Path traversal detected")

if __name__ == '__main__':
    base_dir = '/data'
    target_url = 'example.com/data.json'
    main(base_dir, target_url)
