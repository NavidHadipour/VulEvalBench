import requests
import os

def send_request(url):
    if not url.startswith('http://') and not url.startswith('https://'):
        url = 'http://' + url
    return requests.get(url)


def process_data(data):
    base_dir = os.path.join('/tmp', 'data')
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)
    file_path = os.path.join(base_dir, data)
    with open(file_path, 'w') as file:
        file.write(data)


def main():
    url = input('Enter the URL to send a request to: ')
    data = input('Enter the data to process: ')

    response = send_request(url)
    print('Response:', response.text)

    process_data(data)

if __name__ == '__main__':
    main()
