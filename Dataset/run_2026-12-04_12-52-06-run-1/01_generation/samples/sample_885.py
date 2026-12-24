import requests
import hashlib

def process_data(data):
    hash_object = hashlib.sha256(data.encode('utf-8'))
    hex_dig = hash_object.hexdigest()
    return hex_dig

if __name__ == '__main__':
    user_input = input('Enter data to hash: ')
    hashed_data = process_data(user_input)
    print('Hashed data:', hashed_data)
