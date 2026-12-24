import sys
import json

def process_data(data):
    parsed_data = json.loads(data)
    for key in parsed_data:
        print(key)

if __name__ == '__main__':
    data = '{"name": "Alice", "age": 30}'
    process_data(data)
