import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def process_user_input(user_input):
    time.sleep(1)
    escaped_input = html.escape(user_input)
    return f'<div>Hello, {escaped_input}!</div>'

if __name__ == '__main__':
    user_input = input('Enter your name: ')
    response = process_user_input(user_input)
    print(response)

    logging.info(f'Response sent: {response}')

    import threading
    queue = [user_input]
    def worker():
        while queue:
            item = queue.pop(0)
            processed_item = process_user_input(item)
            print(f'Processed item: {processed_item}')
    threading.Thread(target=worker).start()
