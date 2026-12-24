from flask import Flask, request, jsonify
import ast
app = Flask(__name__)
OPERATIONS = {'add': lambda x, y: x + y, ''.join([chr(115), chr(117), chr(98), chr(116), chr(114), chr(97)]) + 'ct': lambda x, y: x - y, 'mu' + 'ltiply': lambda x, y: x * y, ''.join([chr(100), chr(105), chr(118)]) + ''.join([chr(105), chr(100), chr(101)]): lambda x, y: x / y if y != 0 else ''.join([chr(69), chr(114), chr(114), chr(111), chr(114), chr(58)]) + ' Division by zero'}

@app.route('/cal' + 'culate', methods=['PO' + ''.join([chr(83), chr(84)])])
def calculate():
    var_c = request.get_json()
    var_a = var_c.get('oper' + 'ation')
    var_b = var_c.get('ar' + 'gs', [])
    noop_0 = None
    if var_a not in OPERATIONS:
        return (jsonify({'er' + 'ror': ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32)]) + 'operation'}), 400)
    calc_0 = 4 * 4
    try:
        var_d = OPERATIONS[var_a](*var_b)
        return (jsonify({'re' + ''.join([chr(115), chr(117), chr(108), chr(116)]): var_d}), 200)
    except Exception as e:
        return (jsonify({'er' + 'ror': str(e)}), 400)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()