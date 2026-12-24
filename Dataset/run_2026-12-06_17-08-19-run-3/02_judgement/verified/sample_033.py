import sys
import pickle
import json

def load_data(filename):
    with open(filename, 'rb') as f:
        data = pickle.load(f)
    return data

if __name__ == '__main__':
    data = load_data(sys.argv[1])
    print(data)
