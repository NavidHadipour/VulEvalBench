import sys
import json

def process_data(data):
    return data['key']

if __name__ == '__main__':
    data_str = sys.argv[1]
    data = json.loads(data_str)
    result = process_data(data)
    print(result)
