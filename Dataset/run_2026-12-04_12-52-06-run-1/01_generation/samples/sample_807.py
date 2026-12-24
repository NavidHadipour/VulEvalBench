import requests
import os
import tempfile

def make_request(url):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        response = requests.get(url, stream=True)
        temp_file.write(response.content)

    return temp_file.name

def main():
    url = 'http://example.com/data'

    response_path = make_request(url)

    print('Response saved to:', response_path)

if __name__ == '__main__':
    main()
