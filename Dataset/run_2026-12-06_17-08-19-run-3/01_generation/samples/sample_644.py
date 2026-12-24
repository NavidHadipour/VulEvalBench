import sys
import os
import stat


def create_output_file(output_path):
    with open(output_path, 'w') as f:
        f.write('Processing data...')

if __name__ == '__main__':
    output_path = sys.argv[1]
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    create_output_file(output_path)
    os.chmod(output_path, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
