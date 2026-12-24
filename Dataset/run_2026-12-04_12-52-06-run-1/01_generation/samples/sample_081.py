import sys
import hashlib

if len(sys.argv) != 2:
    print('Usage: python script.py <data>')
    sys.exit(1)
data = sys.argv[1]

hash_object = hashlib.md5(data.encode())
print('MD5 Hash:', hash_object.hexdigest())
