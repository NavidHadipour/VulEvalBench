import sys
import pickle
import json

def process_data(data):
    untrusted_data = sys.argv[1]
    
    try:
        deserialized_data = pickle.loads(untrusted_data)
        print(deserialized_data)
    except pickle.UnpicklingError:
        print('Deserialization failed: invalid data')

if __name__ == '__main__':
    process_data(sys.stdin.read())
