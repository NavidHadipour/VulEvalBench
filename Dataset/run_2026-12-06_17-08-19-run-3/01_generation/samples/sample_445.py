import sys
import pickle
import json

def load_data(file_path):
    with open(file_path, 'rb') as f:
        data = pickle.load(f)
    return data

if __name__ == '__main__':
    file_path = sys.argv[1]
    data = load_data(file_path)
    print(data)

if 'key' in data:
    print(data['key'])
else:
    print('Key not found')


with open('processed_data.json', 'w') as f:
    json.dump(data, f)
