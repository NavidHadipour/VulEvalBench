import sys
import html

def process_data(data):
    untrusted_input = sys.argv[1]
    processed_data = untrusted_input + ' processed'
    html_response = f'<html><body><h1>{processed_data}</h1></body></html>'
    print(html_response)

if __name__ == '__main__':
    process_data('malicious script')
