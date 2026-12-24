import requests
import os
import stat

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        content = response.content
        with open('data.txt', 'wb', mode=0o777) as file:
            file.write(content)
        return 'Data fetched and saved successfully'
    else:
        return 'Failed to fetch data'

if __name__ == '__main__':
    url = 'https://example.com/data'
    result = fetch_data(url)
    print(result)
