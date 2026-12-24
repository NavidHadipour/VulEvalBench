import argparse
import sys
import os
import stat

def run_tool(args):
    file_path = args.file
    if not os.path.exists(file_path):
        print(f'File {file_path} does not exist.')
        sys.exit(1)

    file_mode = stat.S_IRUSR | stat.S_IWUSR
    os.chmod(file_path, file_mode)

    print(f'File {file_path} has been created with permissions 600.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Tool to create a file with least-privilege permissions.')
    parser.add_argument('--file', type=str, required=True, help='Path to the file to create.')

    args = parser.parse_args()

    run_tool(args)
