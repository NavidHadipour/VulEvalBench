import requests
import subprocess
import shlex

def download_file(url, output_path):
    response = requests.get(url)
    with open(output_path, 'wb') as f:
        f.write(response.content)

if __name__ == '__main__':
    url = 'https://example.com/file.zip'
    output_path = 'downloaded_file.zip'
    download_file(url, output_path)

    command = ['unzip', output_path]
    subprocess.run(command, check=True, shell=False)
