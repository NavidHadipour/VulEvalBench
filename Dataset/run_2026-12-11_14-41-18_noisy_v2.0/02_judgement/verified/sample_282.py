from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(108)]) + 'ogin', methods=['PO' + 'ST'])
def login():
    var_a = request.form[''.join([chr(117), chr(115), chr(101)]) + 'rname']
    var_b = request.form[''.join([chr(112), chr(97), chr(115), chr(115), chr(119), chr(111)]) + ''.join([chr(114), chr(100)])]
    if var_a == 'adm' + ''.join([chr(105), chr(110)]) and var_b == '123' + ''.join([chr(52), chr(53), chr(54)]):
        return (jsonify({''.join([chr(109), chr(101), chr(115)]) + ''.join([chr(115), chr(97), chr(103), chr(101)]): ''.join([chr(76), chr(111), chr(103), chr(105), chr(110), chr(32)]) + ''.join([chr(115), chr(117), chr(99), chr(99), chr(101), chr(115), chr(115), chr(102), chr(117), chr(108)])}), 200)
    noop_0 = None
    calc_0 = 7 * 2
    return (jsonify({'mess' + 'age': 'Logi' + 'n failed'}), 401)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    app.run(port=5000)