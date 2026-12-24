from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(108)]) + ''.join([chr(111), chr(103), chr(105), chr(110)]), methods=[''.join([chr(80), chr(79)]) + 'ST'])
def login():
    var_a = request.json[''.join([chr(117), chr(115), chr(101), chr(114), chr(110), chr(97)]) + 'me']
    var_b = request.json['pass' + 'word']
    noop_0 = None
    var_c = os.getenv(''.join([chr(65), chr(80), chr(73)]) + ''.join([chr(95), chr(80), chr(65), chr(83), chr(83), chr(87), chr(79), chr(82), chr(68)]))
    calc_0 = 18 * 9
    if var_b == var_c:
        return (jsonify({'mess' + ''.join([chr(97), chr(103), chr(101)]): 'Login success' + ''.join([chr(102), chr(117), chr(108)])}), 200)
    else:
        return (jsonify({'mess' + 'age': ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(99), chr(114), chr(101)]) + 'dentials'}), 401)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    app.run()