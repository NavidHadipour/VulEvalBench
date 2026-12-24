import sys
import pickle
import json

input_data = sys.argv[1]

try:
    deserialized_data = json.loads(input_data)
    print(deserialized_data)
except json.JSONDecodeError:
    print('Invalid JSON input')
