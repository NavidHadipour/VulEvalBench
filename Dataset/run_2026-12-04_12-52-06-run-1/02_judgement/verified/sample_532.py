import sys
import pickle
import json
def process_data(data):
    try:
        deserialized_data = pickle.loads(data)
        print(deserialized_data)
    except (pickle.UnpicklingError, EOFError) as e:
        print(f'Error deserializing data: {e}')
