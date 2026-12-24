import argparse
import sys
import os
import tempfile

def main(args):
    temp_file = tempfile.NamedTemporaryFile(delete=False)

    temp_file.write(b'Some sensitive data')

    print(temp_file.name)

    temp_file.close()
    os.unlink(temp_file.name)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='An example tool with an insecure temporary file vulnerability')
    parser.add_argument('filename', help='The name of the output file')
    args = parser.parse_args()

    main(args)
