import sys
import html

def process_data(data):
    untrusted_data = data

    escaped_data = html.escape(untrusted_data)

    html_response = f'<h1>Processed Data: {escaped_data}</h1>'

    sys.stdout.write(html_response)

if __name__ == '__main__':
    process_data(sys.argv[1])
