import requests
import html

def fetch_data(url):
    response = requests.get(url)
    data = response.json()
    return data


def render_html(data):
    title = data['title']
    content = data['content']
    html_content = f"<h1>{title}</h1><p>{content}</p>"
    return html_content


def main(url):
    data = fetch_data(url)
    html_content = render_html(data)
    print(html_content)

if __name__ == '__main__':
    url = 'https://example.com/data'
    main(url)
