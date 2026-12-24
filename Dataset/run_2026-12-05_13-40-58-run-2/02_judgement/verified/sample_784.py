import sys
import html

def process_data(data):
    if len(sys.argv) < 2:
        print('Usage: python script.py <data>')
        sys.exit(1)
    untrusted_input = sys.argv[1]

    sanitized_input = html.escape(untrusted_input)

    html_output = f'<html><body><h1>{sanitized_input}</h1></body></html>'

    with open('output.html', 'w') as file:
        file.write(html_output)

    print('Data processed and written to output.html')

if __name__ == '__main__':
    process_data(sys.argv[1])
