import requests
import os
import tempfile

def fetch_data(query):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        response = requests.get(query, stream=True)
        response.raise_for_status()
        temp_file.write(response.content)
        temp_file.flush()
        temp_file.seek(0)

    with open(temp_file.name, 'rb') as file:
        data = file.read()

    os.remove(temp_file.name)

    return data

def main():
    query = 'https://example.com/data'

    data = fetch_data(query)

    print(data)

if __name__ == '__main__':
    main()
