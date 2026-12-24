import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def fetch_data(user_id):
    return f'<script>alert("Hi there!")</script>'

def process_data(data):
    return data

def generate_html(data):
    return f'<html><body>{html.escape(data)}</body></html>'

if __name__ == '__main__':
    user_id = 'user123'
    data = fetch_data(user_id)
    processed_data = process_data(data)
    html_response = generate_html(processed_data)
    logging.info(html_response)
    time.sleep(1)
