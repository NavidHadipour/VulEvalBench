import sys
import html

def process_data(data):
    processed_data = data.replace('\n', '<br>').replace(' ', '&nbsp;')
    print(html.escape(processed_data))

if __name__ == '__main__':
    data = sys.argv[1]
    process_data(data)
