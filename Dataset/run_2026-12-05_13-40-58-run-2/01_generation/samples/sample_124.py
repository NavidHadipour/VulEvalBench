import requests
import html

def fetch_data(url):
    response = requests.get(url)
    data = response.text
    return data

def render_template(template, data):
    escaped_data = html.escape(data)
    return template.replace('{{data}}', escaped_data)

if __name__ == '__main__':
    url = 'http://example.com/data'
    template = 'Hello, {{data}}!'
    data = fetch_data(url)
    rendered = render_template(template, data)
    print(rendered)
