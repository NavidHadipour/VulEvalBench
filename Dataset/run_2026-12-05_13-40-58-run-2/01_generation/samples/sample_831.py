import requests
import html

def fetch_and_render(url):
    response = requests.get(url)
    data = response.json()
    title = data['title']
    content = data['content']

    escaped_title = html.escape(title)
    escaped_content = html.escape(content)

    html_response = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{escaped_title}</title>
    </head>
    <body>
        <h1>{escaped_title}</h1>
        <p>{escaped_content}</p>
    </body>
    </html>
    """

    return html_response

if __name__ == '__main__':
    url = 'https://api.example.com/article'
    print(fetch_and_render(url))
