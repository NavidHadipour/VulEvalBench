import requests
import os
import stat

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        os.chmod('data.json', stat.S_IRUSR | stat.S_IWUSR | stat.S_IXUSR)
        return data
    else:
        return None

def main():
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    if data:
        print('Data fetched successfully:', data)
    else:
        print('Failed to fetch data.')

if __name__ == '__main__':
    main()
