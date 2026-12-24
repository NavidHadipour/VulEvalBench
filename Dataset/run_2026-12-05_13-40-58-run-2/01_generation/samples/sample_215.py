import argparse
import sys
import html

def process_input(input_data):
    sanitized_data = html.escape(input_data)
    html_response = f'<html><body><h1>{sanitized_data}</h1></body></html>'
    return html_response

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process input and generate an HTML response')
    parser.add_argument('input', type=str, help='Input data to process')
    args = parser.parse_args()

    input_data = args.input

    html_response = process_input(input_data)

    print(html_response)
