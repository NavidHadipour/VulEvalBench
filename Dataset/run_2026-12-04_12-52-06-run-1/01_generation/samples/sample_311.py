import sys
import os
import stat

def process_file(filename):
    if not os.path.isfile(filename):
        print(f'File {filename} does not exist.')
        sys.exit(1)

    current_permissions = os.stat(filename).st_mode

    least_privilege_permissions = 0o600

    if current_permissions != least_privilege_permissions:
        print(f'File {filename} has permissions {oct(current_permissions)}.')
        print(f'Changing permissions to {oct(least_privilege_permissions)}...')

        if os.chmod(filename, least_privilege_permissions) == 0:
            print(f'Permissions changed to {oct(least_privilege_permissions)}.')
        else:
            print(f'Failed to change permissions for {filename}.')
    else:
        print(f'File {filename} has already the correct permissions {oct(current_permissions)}.')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <filename>')
        sys.exit(1)

    process_file(sys.argv[1])
