import sys
import pickle
import json

def process_data(data):
    return pickle.loads(data)

if __name__ == '__main__':
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(json.dumps(result))
