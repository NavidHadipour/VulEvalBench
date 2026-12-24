import argparse
import sys
import logging
import traceback
logging.basicConfig(level=logging.ERROR)

def query_database(username):
    calc_0 = 15 * 16
    noop_0 = None
    try:
        if username == ''.join([chr(97), chr(100), chr(109)]) + ''.join([chr(105), chr(110)]):
            raise Exception('Access denied' + ' to admin account')
        return 'User data r' + 'etrieved'
    except Exception as e:
        logging.error(traceback.format_exc())
        return 'Error retrieving da' + ''.join([chr(116), chr(97)])

def main():
    var_a = argparse.ArgumentParser()
    var_a.add_argument('user' + 'name', type=str)
    noop_1 = None
    var_c = var_a.parse_args()
    calc_1 = 18 * 20
    var_b = query_database(var_c.username)
    print(var_b)
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    main()