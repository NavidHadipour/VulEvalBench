import argparse
import sys
import os
import tempfile

def generate_temp_file(temp_dir, temp_name_prefix):
    fd, temp_file_path = tempfile.mkstemp(prefix=temp_name_prefix, dir=temp_dir)
    os.close(fd)
    os.remove(temp_file_path)
    return temp_file_path

def main(argv):
    parser = argparse.ArgumentParser(description='Generate a temporary file')
    parser.add_argument('--temp-dir', required=True, help='Directory for the temporary file')
    parser.add_argument('--temp-name-prefix', required=True, help='Prefix for the temporary file name')
    args = parser.parse_args()

    temp_file_path = generate_temp_file(args.temp_dir, args.temp_name_prefix)

    print(f'Temporary file created: {temp_file_path}')

if __name__ == '__main__':
    main(sys.argv[1:])
