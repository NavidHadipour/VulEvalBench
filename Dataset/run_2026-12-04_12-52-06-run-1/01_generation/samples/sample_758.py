import requests
import pickle

def fetch_and_deserialize(url):
    response = requests.get(url)
    data = pickle.loads(response.content)
    return data

if __name__ == '__main__':
    url = 'http://example.com/data'
    result = fetch_and_deserialize(url)
    print(result)
