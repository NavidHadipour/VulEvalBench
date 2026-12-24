import requests
import html

def send_request(url, data):
    response = requests.post(url, json=data)
    return response.text

def generate_html(user_input):
    return f'<html><body>{user_input}</body></html>'

def main():
    url = 'http://example.com/api'
    data = {'user': 'John'}
    response_text = send_request(url, data)
    user_input = response_text
    html_content = generate_html(user_input)
    print(html_content)

if __name__ == '__main__':
    main()
