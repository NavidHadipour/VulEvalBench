import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process an item using an environment variable for credentials')
parser.add_argument('--item', type=str, required=True, help='The item to process')

item = parser.parse_args().item
credentials = os.getenv('MY_CREDENTIALS')

def process_item(item, credentials):
    print(f'Processing item {item} with credentials {credentials}')

process_item(item, credentials)
