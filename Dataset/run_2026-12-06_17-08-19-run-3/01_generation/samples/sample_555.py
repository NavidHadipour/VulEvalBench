import sys
import os
import tempfile

def process_data(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data)
        temp_file_path = temp_file.name
    with open(temp_file_path, 'r') as file:
        processed_data = file.read()
    return processed_data

def main():
    data = sys.argv[1]
    result = process_data(data)
    print(result)

if __name__ == '__main__':
    main()
