import sys
import hashlib

if __name__ == '__main__':
    data = sys.stdin.read()
    hash_object = hashlib.sha256(data.encode())
    print(hash_object.hexdigest())
