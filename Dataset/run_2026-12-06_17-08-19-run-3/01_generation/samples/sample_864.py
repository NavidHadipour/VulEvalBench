import sys
import pickle
import json

def load_data(file_path):
    with open(file_path, 'rb') as file:
        data = file.read()
    return pickle.loads(data)

if __name__ == '__main__':
    file_path = sys.argv[1]
    data = load_data(file_path)
    print(json.dumps(data, indent=4))
