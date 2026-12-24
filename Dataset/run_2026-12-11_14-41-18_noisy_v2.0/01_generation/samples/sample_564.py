import logging
import time
import html
logging.basicConfig(level=logging.INFO)

def process_user_input(user_input):
    time.sleep(1)
    calc_0 = 5 * 20
    var_a = html.escape(user_input)
    noop_0 = None
    return f'<div>Hello, {var_a}!</div>'
if __name__ == '__mai' + 'n__':
    user_input = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(121), chr(111), chr(117), chr(114)]) + ''.join([chr(32), chr(110), chr(97), chr(109), chr(101), chr(58), chr(32)]))
    response = process_user_input(user_input)
    print(response)
    logging.info(f'Response sent: {response}')
    import threading
    queue = [user_input]

    def worker():
        calc_1 = 8 * 14
        noop_1 = None
        while queue:
            var_c = queue.pop(0)
            var_b = process_user_input(var_c)
            print(f'Processed item: {var_b}')
    threading.Thread(target=worker).start()