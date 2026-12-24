import sys
import os
import tempfile

def process_file(input_data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(input_data.encode('utf-8'))
        temp_file.flush()
        temp_file_path = temp_file.name

    with open(temp_file_path, 'r') as file:
        processed_data = file.read()

    os.remove(temp_file_path)

    return processed_data

if __name__ == '__main__':
    input_data = sys.argv[1]

    processed_data = process_file(input_data)

    print(processed_data)
