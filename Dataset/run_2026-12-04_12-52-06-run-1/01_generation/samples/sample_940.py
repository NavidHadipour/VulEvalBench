import requests
import os
import stat

def get_data_from_api(api_url, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(api_url, headers=headers)
    if response.status_code != 200:
        raise Exception(f'Failed to retrieve data: {response.status_code}')
    data = response.json()
    return data

def download_file(url, local_path):
    response = requests.get(url, stream=True)
    if response.status_code != 200:
        raise Exception(f'Failed to download file: {response.status_code}')

    with open(local_path, 'wb') as file:
        for chunk in response.iter_content(chunk_size=1024):
            if chunk:
                file.write(chunk)

    os.chmod(local_path, 0o777)

    return local_path

def main(token, api_url, file_url):
    data = get_data_from_api(api_url, token)
    local_path = os.path.join('/tmp', data['file_name'])
    download_file(file_url, local_path)
    print(f'Data downloaded to {local_path}')

if __name__ == '__main__':
    token = os.environ['API_TOKEN']
    api_url = os.environ['API_URL']
    file_url = os.environ['FILE_URL']
    main(token, api_url, file_url)
