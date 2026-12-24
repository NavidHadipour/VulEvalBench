import sys
import os
import stat

def create_log_file(log_name):
    calc_0 = 14 * 5
    noop_0 = None
    with open(log_name, 'w') as var_a:
        var_a.write(''.join([chr(76), chr(111), chr(103), chr(32), chr(102), chr(105), chr(108), chr(101)]) + ''.join([chr(32), chr(99), chr(114), chr(101), chr(97), chr(116), chr(101), chr(100), chr(32), chr(97), chr(116), chr(32)]) + str(os.getcwd()))
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    log_name = sys.argv[1]
    create_log_file(log_name)
    os.chmod(log_name, 511)