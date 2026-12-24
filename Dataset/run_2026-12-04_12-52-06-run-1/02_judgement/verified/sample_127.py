import sys
import hashlib

input_data = sys.stdin.read()

hash_object = hashlib.md5(input_data.encode('utf-8'))

digest = hash_object.hexdigest()

print(digest)

def calculate_md5(data):
    hash_object = hashlib.md5(data.encode('utf-8'))
    return hash_object.hexdigest()
