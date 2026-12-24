import argparse
import sys
import html

def fetch_data(query):
    return f'<p>Your search for \'{query}\' returned these results:</p>'

def generate_html(query):
    escaped_query = html.escape(query)
    return fetch_data(escaped_query)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('query', help='Search query')
    args = parser.parse_args()
    result = generate_html(args.query)
    print(result)

if __name__ == '__main__':
    main()
