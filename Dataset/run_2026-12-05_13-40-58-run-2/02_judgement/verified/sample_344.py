import argparse
import sys
import html

def process_query(query):
    return {'user': query, 'message': 'Hello, {}!'.format(query)}

def generate_html(user, message):
    escaped_user = html.escape(user)
    escaped_message = html.escape(message)

    html_response = f'<html><body><h1>{escaped_user}</h1><p>{escaped_message}</p></body></html>'
    return html_response

def main(argv):
    parser = argparse.ArgumentParser(description='Process a query and generate an HTML response.')
    parser.add_argument('query', help='User query')
    args = parser.parse_args()

    result = process_query(args.query)

    html_response = generate_html(result['user'], result['message'])

    sys.stdout.write(html_response)

if __name__ == '__main__':
    main(sys.argv[1:])
