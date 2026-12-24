import argparse
import sys
import os
import tempfile

def main(argv):
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('input', type=str, help='Input file to process')
    args = parser.parse_args()
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Insecure content')
        temp_file.flush()
    os.system(f'rm {temp_file.name}')
    print('File created and deleted.')
if __name__ == '__main__':
    main(sys.argv[1:])
