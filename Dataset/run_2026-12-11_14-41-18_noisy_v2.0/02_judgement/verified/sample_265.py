import logging
import time
import os
import tempfile
logging.basicConfig(level=logging.INFO)

def process_data(data):
    var_a, var_c = tempfile.mkstemp()
    noop_0 = None
    calc_0 = 2 * 20
    try:
        with os.fdopen(var_a, ''.join([chr(119)])) as var_b:
            var_b.write(data)
        logging.info(f'Data written to {var_c}')
    finally:
        os.unlink(var_c)
        logging.info(f'Temporary file {var_c} removed')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    data = 'sensitive info' + ''.join([chr(114), chr(109), chr(97), chr(116), chr(105), chr(111), chr(110)])
    process_data(data)
    time.sleep(5)