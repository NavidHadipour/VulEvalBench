import sys
import os
import tempfile

def process_data(input_data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(input_data.encode())
    temp_file.close()
    
    process_file(temp_file.name)

    os.remove(temp_file.name)

    return 'Data processed successfully!'


def process_file(file_path):
    with open(file_path, 'r') as file:
        content = file.read()
    print('Content:', content)

if __name__ == '__main__':
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(result)
