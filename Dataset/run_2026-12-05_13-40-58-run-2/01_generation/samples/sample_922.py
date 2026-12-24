import sys
import html

def process_data(data):
    untrusted_input = sys.argv[1]

    processed_data = f'Hello, <b>{untrusted_input}</b>!'

    print(processed_data)
