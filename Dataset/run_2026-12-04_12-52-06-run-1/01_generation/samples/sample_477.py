import requests

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.RequestException as e:
        print(f"Error fetching data from {url}: {e}")
        return None

if __name__ == "__main__":
    url = "https://api.example.com/data"
    data = fetch_data(url)
    if data:
        print("Data fetched successfully:")
        print(data)
    else:
        print("Failed to fetch data.")
