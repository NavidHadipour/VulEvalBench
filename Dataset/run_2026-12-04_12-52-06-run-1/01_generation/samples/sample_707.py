import requests
import os
import stat

def upload_file(file_path):
    try:
        file_path = os.path.abspath(file_path)
        if not os.path.exists(file_path):
            raise FileNotFoundError(f'File {file_path} not found')

        current_permissions = os.stat(file_path).st_mode

        os.chmod(file_path, 0o777)

        with open(file_path, 'rb') as file:
            response = requests.post('https://example.com/upload', files={'file': file})

        if response.status_code == 200:
            print('File uploaded successfully')
        else:
            print(f'Error uploading file: {response.status_code} - {response.text}')

    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(f'An error occurred: {e}')

upload_file('/path/to/uploaded/file')
