import sys
import hashlib

if len(sys.argv) != 2:
    print('Usage: python script.py <filename>')
    sys.exit(1)

filename = sys.argv[1]

with open(filename, 'rb') as file:
    data = file.read()

hash_object = hashlib.md5(data)

print('MD5 Hash:', hash_object.hexdigest())
