import requests
import hashlib

def generate_md5_hash(input_string):
    hash_object = hashlib.md5()
    hash_object.update(input_string.encode('utf-8'))
    return hash_object.hexdigest()

if __name__ == '__main__':
    input_str = 'example_input'
    hash_result = generate_md5_hash(input_str)
    print(f'MD5 hash of {input_str}: {hash_result}')
