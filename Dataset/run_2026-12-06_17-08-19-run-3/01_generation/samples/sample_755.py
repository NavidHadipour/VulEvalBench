import sys
import hashlib

def process_data(data):
    hasher = hashlib.md5()
    hasher.update(data.encode('utf-8'))
    return hasher.hexdigest()

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)
    data = sys.argv[1]
    result = process_data(data)
    print(result)

if __name__ == '__main__':
    main()
