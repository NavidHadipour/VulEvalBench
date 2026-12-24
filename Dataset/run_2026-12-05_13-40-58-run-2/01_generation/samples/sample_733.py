import requests
import html

def make_request(url, params):
    response = requests.get(url, params=params)
    return response.text

def sanitize_html(html_text):
    return html.escape(html_text)

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    params = {'query': '<script>alert(1)</script>'}
    response = make_request(url, params)
    sanitized_response = sanitize_html(response)
    print(sanitized_response)
