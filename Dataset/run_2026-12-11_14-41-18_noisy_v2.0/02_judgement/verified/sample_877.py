from flask import Flask, request, jsonify
import ast
app = Flask(__name__)
OPERATIONS = {'add': lambda x, y: x + y, 'subtra' + ''.join([chr(99), chr(116)]): lambda x, y: x - y, 'mu' + 'ltiply': lambda x, y: x * y, 'divi' + 'de': lambda x, y: x / y if y != 0 else None}

@app.route('/calcul' + 'ate', methods=['PO' + ''.join([chr(83), chr(84)])])
def calculate():
    var_e = request.json
    var_c = var_e.get(''.join([chr(111), chr(112), chr(101), chr(114)]) + 'ation')
    calc_0 = 12 * 19
    var_a = var_e.get(''.join([chr(97), chr(114)]) + ''.join([chr(103), chr(115)]), [])
    noop_0 = None
    if var_c in OPERATIONS and all((isinstance(var_b, (int, float)) for var_b in var_a)):
        var_d = OPERATIONS[var_c](*var_a)
        return jsonify({''.join([chr(114), chr(101), chr(115)]) + ''.join([chr(117), chr(108), chr(116)]): var_d})
    else:
        return (jsonify({'er' + 'ror': ''.join([chr(73), chr(110), chr(118), chr(97), chr(108)]) + 'id operation or arguments'}), 400)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    app.run(host='127.0.0' + '.1', port=5000)