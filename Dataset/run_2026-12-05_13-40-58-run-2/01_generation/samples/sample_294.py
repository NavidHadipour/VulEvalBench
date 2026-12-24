import sys
import html

def process_data(data):
    escaped_data = html.escape(data)
    print(f'Processed data: {escaped_data}')

def main():
    untrusted_input = '<script>alert("XSS")</script>'
    process_data(untrusted_input)

if __name__ == '__main__':
    main()
