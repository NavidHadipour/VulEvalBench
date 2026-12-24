import requests
import html

def fetch_data(url):
    response = requests.get(url)
    return response.text

def render_page(data):
    title = data.get('title', 'Default Title')
    content = data.get('content', 'Default Content')
    html_content = f'<html><head><title>{title}</title></head><body>{content}</body></html>'
    return html_content

if __name__ == '__main__':
    user_input = input('Enter URL: ')
    data = fetch_data(user_input)
    page = render_page(data)
    print(page)
