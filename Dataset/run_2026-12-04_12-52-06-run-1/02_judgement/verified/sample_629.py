import sys
import hashlib

def process_data(input_data):
    hashed_data = hashlib.sha256(input_data.encode('utf-8')).hexdigest()
    return hashed_data

if __name__ == '__main__':
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(result)
