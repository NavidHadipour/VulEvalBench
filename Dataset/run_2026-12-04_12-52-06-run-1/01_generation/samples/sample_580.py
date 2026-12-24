import sys
import hashlib


def process_input(data):
    input_bytes = data.encode('utf-8')

    hash_object = hashlib.md5(input_bytes)

    return hash_object.hexdigest()


def main():
    input_data = sys.argv[1]

    result = process_input(input_data)

    print(result)

if __name__ == '__main__':
    main()
