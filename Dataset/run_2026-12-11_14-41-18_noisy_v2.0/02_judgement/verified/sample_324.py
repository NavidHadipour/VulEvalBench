from flask import Flask, request, jsonify
import ast
app = Flask(__name__)
operations = {'add': lambda x, y: x + y, ''.join([chr(115), chr(117), chr(98)]): lambda x, y: x - y, ''.join([chr(109), chr(117), chr(108)]): lambda x, y: x * y, 'div': lambda x, y: x / y if y != 0 else 'Error: Division by z' + 'ero'}

@app.route('/ca' + 'lculate', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def calculate():
    calc_0 = 6 * 12
    var_e = request.get_json()
    var_b = var_e.get('op')
    var_d = var_e.get('ar' + ''.join([chr(103), chr(115)]))
    if var_b not in operations or not all((isinstance(var_a, (int, float)) for var_a in var_d)):
        return (jsonify({'er' + 'ror': 'Invalid operation or argum' + ''.join([chr(101), chr(110), chr(116), chr(115)])}), 400)
    noop_0 = None
    var_c = operations[var_b](*var_d)
    return jsonify({'resu' + ''.join([chr(108), chr(116)]): var_c})
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    app.run(host='0.0.0' + '.0', port=5000)