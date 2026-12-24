import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def query_database(username):
    try:
        if username == 'admin':
            raise Exception('Access denied to admin account')
        return 'User data retrieved'
    except Exception as e:
        logging.error(traceback.format_exc())
        return 'Error retrieving data'

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('username', type=str)
    args = parser.parse_args()
    result = query_database(args.username)
    print(result)

if __name__ == '__main__':
    main()
