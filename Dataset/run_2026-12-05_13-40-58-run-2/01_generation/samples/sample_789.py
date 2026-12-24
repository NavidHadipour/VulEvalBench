import argparse
import sys
import html

def main(args):
    query = args.query
    escaped_query = html.escape(query)
    response = f'<h1>{escaped_query}</h1>'
    sys.stdout.write(response)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='CWE-79 XSS Example')
    parser.add_argument('--query', required=True, help='Query to display')
    args = parser.parse_args()
    main(args)
