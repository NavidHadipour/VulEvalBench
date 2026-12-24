import sys
import os
import tempfile

def process_file(file_path):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        with open(file_path, 'rb') as original_file:
            temp_file.write(original_file.read())

        processed_content = temp_file.read()

    os.remove(temp_file.name)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <file_path>')
        sys.exit(1)

    file_path = sys.argv[1]

    process_file(file_path)

    print('File processed successfully.')
