import sys
import hashlib

def process_data(data):
    md5_hash = hashlib.md5(data.encode()).hexdigest()
    return md5_hash

def main():
    input_data = sys.argv[1]
    output = process_data(input_data)
    print(output)
if __name__ == '__main__':
    main()
