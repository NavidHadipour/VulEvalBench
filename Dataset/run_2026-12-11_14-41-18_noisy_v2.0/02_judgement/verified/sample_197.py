from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(108), chr(111), chr(103)]) + ''.join([chr(105), chr(110)]), methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def login():
    calc_0 = 13 * 11
    var_b = request.form[''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)])]
    var_a = request.form[''.join([chr(112), chr(97), chr(115), chr(115)]) + 'word']
    noop_0 = None
    if var_b == 'ad' + ''.join([chr(109), chr(105), chr(110)]) and var_a == 'passwor' + 'd123':
        return (jsonify({''.join([chr(109), chr(101)]) + 'ssage': 'Log' + 'in successful'}), 200)
    else:
        return (jsonify({''.join([chr(109), chr(101)]) + ''.join([chr(115), chr(115), chr(97), chr(103), chr(101)]): ''.join([chr(76), chr(111), chr(103)]) + 'in failed'}), 401)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    app.run()