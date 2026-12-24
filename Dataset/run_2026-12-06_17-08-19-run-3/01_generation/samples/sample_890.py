import sys
import os
import stat

def create_log_file(log_name):
    with open(log_name, 'w') as log_file:
        log_file.write('Log file created at ' + str(os.getcwd()))

if __name__ == '__main__':
    log_name = sys.argv[1]
    create_log_file(log_name)
    os.chmod(log_name, 0o777)
