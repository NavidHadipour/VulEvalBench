import sys
import os
import tempfile

def process_data(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data.encode('utf-8'))
        temp_file.flush()

    return temp_file.name

if __name__ == '__main__':
    input_data = sys.argv[1]

    output_file_path = process_data(input_data)

    print(output_file_path)
