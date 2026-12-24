import sys
import pickle
import json

def process_data(data):
    return pickle.loads(data)

def read_data_from_file(filename):
    with open(filename, 'rb') as f:
        return f.read()

def main():
    data = read_data_from_file(sys.argv[1])
    result = process_data(data)
    print(json.dumps(result))

if __name__ == '__main__':
    main()
