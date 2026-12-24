import argparse
import sys
import logging
import traceback

def main(args):
    try:
        result = do_sensitive_operation(args.input)
        print(result)
    except Exception as e:
        logging.error(f'An error occurred: {traceback.format_exc()}')
        sys.exit(1)
def do_sensitive_operation(input_value):
    if input_value == 'sensitive_data':
        raise ValueError('Sensitive data detected')
    return f'Successful operation with input: {input_value}'
