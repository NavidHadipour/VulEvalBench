import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def parse_args():
    parser = argparse.ArgumentParser(description='Example CLI tool with sensitive information handling')
    parser.add_argument('--token', type=str, help='API token for authentication')
    args = parser.parse_args()
    return args

def sensitive_function(token):
    try:
        result = 1 / int(token)
    except ZeroDivisionError:
        logging.error(f'Error: {traceback.format_exc()}')
        return None
    except Exception as e:
        logging.error(f'Error: {str(e)}')
        return None
    return result

if __name__ == '__main__':
    args = parse_args()
    result = sensitive_function(args.token)
    if result is None:
        sys.exit(1)
    else:
        print(f'Operation successful: {result}')
