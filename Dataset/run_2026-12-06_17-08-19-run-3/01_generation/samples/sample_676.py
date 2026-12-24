import sys
import os
import tempfile


def process_data(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data)
        temp_path = temp_file.name
    os.unlink(temp_path)
    return temp_path

if __name__ == '__main__':
    data = sys.argv[1]
    result = process_data(data)
    print(result)
