import sys
import os
import tempfile

def process_data(input_data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_path = temp_file.name
    temp_file.write(input_data.encode())
    temp_file.close()

    with open(temp_path, 'r') as f:
        processed_data = f.read().upper()

    os.unlink(temp_path)
    return processed_data

if __name__ == '__main__':
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(result)
