import sys
import pickle
import json

def process_data(data):
    try:
        parsed_data = json.loads(data)
        print(parsed_data)
    except json.JSONDecodeError:
        print('Error parsing JSON data.')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python script.py <json_data>')
        sys.exit(1)

    data = sys.argv[1]
    process_data(data)
