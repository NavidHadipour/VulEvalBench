import sys
import json
import hashlib

def process_data(data):
    return data.upper()

def load_data_from_file(filename):
    with open(filename, 'r') as file:
        return json.load(file)

if __name__ == '__main__':
    input_filename = sys.argv[1]
    data = load_data_from_file(input_filename)
    result = process_data(data)
    print(result)
