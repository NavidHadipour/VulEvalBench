import argparse
import sys
import html

def process_query(query):
    untrusted_input = query
    escaped_input = html.escape(untrusted_input)
    print(f'Response: <b>{escaped_input}</b>')


def main():
    parser = argparse.ArgumentParser(description='Process a query and display it in HTML format.')
    parser.add_argument('query', type=str, help='The query string to process.')
    args = parser.parse_args()
    process_query(args.query)

if __name__ == '__main__':
    main()
