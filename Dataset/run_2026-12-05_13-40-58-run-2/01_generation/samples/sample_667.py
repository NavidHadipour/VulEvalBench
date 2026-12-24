import sys
import html

def process_data(input_data):
    query = input_data

    safe_query = html.escape(query)

    html_content = f"<p>Received query: {safe_query}</p>"

    return html_content

if __name__ == '__main__':
    input_data = sys.argv[1]

    result = process_data(input_data)
    print(result)
