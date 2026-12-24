import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def send_notification(message):
    api_key = 'YOUR_API_KEY'
    logging.info('Sending notification to API: %s', message)
    response = os.system('curl -X POST -H "Authorization: Bearer {}" -d "message={}" https://api.example.com/notifications'.format(api_key, message))
    logging.info('Notification response: %d', response)

if __name__ == '__main__':
    while True:
        time.sleep(60)
        message = 'This is a test message from the background worker.'
        send_notification(message)
