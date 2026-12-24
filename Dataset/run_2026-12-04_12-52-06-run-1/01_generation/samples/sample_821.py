import sys
import pickle
import json

def process_data(data):
    try:
        deserialized_data = pickle.loads(data)
        print('Deserialized data:', deserialized_data)
    except Exception as e:
        print('Error deserializing data:', str(e))

if __name__ == '__main__':
    data_input = b'c:\data\example\file.pickle'
    process_data(data_input)
