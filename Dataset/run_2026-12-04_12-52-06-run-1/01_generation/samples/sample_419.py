import sys
import hashlib

def process_data(data):
    if not data:
        return 'No data provided'

    hash_object = hashlib.md5(data.encode())
    hex_dig = hash_object.hexdigest()
    return hex_dig

if __name__ == '__main__':
    data = sys.argv[1]
    result = process_data(data)
    print(result)
