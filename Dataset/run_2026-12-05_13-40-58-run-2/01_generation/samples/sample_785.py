import requests
import html

def fetch_data(url):
    response = requests.get(url)
    return response.json()

def generate_html(html_content):
    escaped_content = html.escape(html_content)
    return f'<html><body>{escaped_content}</body></html>'

def main():
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    html_content = generate_html(data['description'])
    with open('output.html', 'w') as file:
        file.write(html_content)

if __name__ == '__main__':
    main()
