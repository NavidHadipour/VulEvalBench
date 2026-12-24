import requests
import os
import stat

def fetch_data(url, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

def main(token, url):
    try:
        file_path = '/path/to/secret/file'
        with open(file_path, 'w') as file:
            file.write(fetch_data(url, token))
        os.chmod(file_path, 0o600)
        print(f'Data fetched and written to {file_path} with correct permissions.')
    except requests.exceptions.RequestException as e:
        print(f'Request failed: {e}')
    except OSError as e:
        print(f'File permission error: {e}')
if __name__ == '__main__':
    token = 'your_access_token_here'
    url = 'https://api.example.com/data'
    main(token, url)
