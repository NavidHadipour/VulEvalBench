import requests
import logging
import traceback

def make_request(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f"Error making request to {url}: {traceback.format_exc()}")
        return {"error": "An error occurred"}

def main():
    url = "https://api.example.com/data"
    result = make_request(url)
    if result.get("error"):
        print(result.get("error"))
    else:
        print(result)

if __name__ == "__main__":
    main()
