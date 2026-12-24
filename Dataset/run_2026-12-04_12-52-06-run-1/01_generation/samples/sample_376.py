import requests
import hashlib

def process_message(message):
    encoded_message = message.encode('utf-8')

    hash_object = hashlib.md5(encoded_message)
    hash_result = hash_object.hexdigest()

    return hash_result

if __name__ == '__main__':
    user_input = input('Enter a message to hash: ')
    hashed_message = process_message(user_input)
    print(f'Hashed message: {hashed_message}')
