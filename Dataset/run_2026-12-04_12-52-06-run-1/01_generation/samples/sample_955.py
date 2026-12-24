import sys
import os
import tempfile

def process_data(data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    try:
        temp_file.write(data.encode())
        temp_file.flush()
    except Exception as e:
        print(f'Error writing to temporary file: {e}')
        temp_file.close()
        return None
    else:
        with open(temp_file.name, 'rb') as file:
            data = file.read()
        temp_file.close()
        return data

def main(args):
    if len(args) != 1:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = args[0]
    result = process_data(data)
    if result:
        print('Processed data:', result.decode())
    else:
        print('Failed to process data')

if __name__ == '__main__':
    main(sys.argv[1:])
