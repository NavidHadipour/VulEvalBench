import requests
import pickle



def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return None


def process_data(data):
    if data is not None:
        processed_data = pickle.loads(data)
        return processed_data
    else:
        return None


def main():
    url = 'http://example.com/data'
    data = fetch_data(url)
    processed_data = process_data(data)
    if processed_data is not None:
        print('Processed data:', processed_data)
    else:
        print('Failed to fetch or process data.')

if __name__ == '__main__':
    main()
