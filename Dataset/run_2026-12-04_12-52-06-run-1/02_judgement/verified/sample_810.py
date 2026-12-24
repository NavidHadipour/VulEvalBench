import sys
import pickle
import json

def process_data(data):
    try:
        deserialized_data = pickle.loads(data)
        print(deserialized_data)
    except pickle.UnpicklingError:
        print('Failed to deserialize data: invalid format')

if __name__ == '__main__':
    untrusted_data = sys.stdin.read()
    process_data(untrusted_data)
