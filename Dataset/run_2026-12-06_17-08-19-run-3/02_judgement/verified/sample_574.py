import sys
import html

def fetch_data(param):
    return param

def process_data(data):
    return data

def main():
    input_data = sys.argv[1]
    data = fetch_data(input_data)
    processed_data = process_data(data)
    response = f'<html><body>{processed_data}</body></html>'
    print(response)

if __name__ == '__main__':
    main()
