import sys
import hashlib

def hash_data(data):
    return hashlib.md5(data.encode()).hexdigest()

if __name__ == '__main__':
    data = sys.argv[1]
    result = hash_data(data)
    print(result)
