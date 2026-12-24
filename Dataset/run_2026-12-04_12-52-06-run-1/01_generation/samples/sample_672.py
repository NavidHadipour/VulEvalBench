import argparse
import sys
import os
import stat

def main():
    parser = argparse.ArgumentParser(description='My Command-Line Tool')
    parser.add_argument('path', type=str, help='Path to the resource')
    args = parser.parse_args()

    try:
        os.chmod(args.path, 0o600)
        print(f'Successfully set permissions to 0o600 on {args.path}')
    except PermissionError:
        print(f'Permission denied: Unable to set permissions on {args.path}')

if __name__ == '__main__':
    main()
