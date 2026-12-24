import argparse
import sys
import os
import tempfile

def write_temp_file(data):
    with tempfile.NamedTemporaryFile(delete=False) as tf:
        tf.write(data.encode())
        temp_path = tf.name
    return temp_path

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Write data to a temporary file.')
    parser.add_argument('data', type=str, help='Data to write to the temporary file.')
    args = parser.parse_args()
    temp_file_path = write_temp_file(args.data)
    print(f'Data written to {temp_file_path}')
