import sys
import hashlib

def process_data(data):
    hash_object = hashlib.md5(data.encode('utf-8'))
    hash_value = hash_object.hexdigest()
    return hash_value

def main():
    input_data = sys.argv[1]
    output = process_data(input_data)
    print(output)

if __name__ == '__main__':
    main()
