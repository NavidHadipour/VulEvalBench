import sys
import os
import tempfile



def process_data(data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data.encode('utf-8'))
    temp_file.flush()
    temp_file_path = temp_file.name
    return temp_file_path



def main(argv):
    if len(argv) < 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = argv[1]
    temp_file_path = process_data(data)
    print(f'Temporary file created at: {temp_file_path}')



if __name__ == '__main__':
    main(sys.argv)
