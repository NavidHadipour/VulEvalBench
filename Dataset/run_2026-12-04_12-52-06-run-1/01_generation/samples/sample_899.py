import sys
import json

def process_data(data):
    data_dict = json.loads(data)
    print('Processed data:', data_dict)

if __name__ == '__main__':
    data = sys.argv[1]
    process_data(data)
