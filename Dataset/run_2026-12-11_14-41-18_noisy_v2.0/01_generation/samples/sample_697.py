from flask import Flask, request, jsonify
import ast
app = Flask(__name__)
OPERATIONS = {'add': lambda x, y: x + y, ''.join([chr(115), chr(117), chr(98), chr(116), chr(114), chr(97)]) + 'ct': lambda x, y: x - y, 'mul' + ''.join([chr(116), chr(105), chr(112), chr(108), chr(121)]): lambda x, y: x * y, 'di' + ''.join([chr(118), chr(105), chr(100), chr(101)]): lambda x, y: x / y if y != 0 else None}

@app.route(''.join([chr(47), chr(99), chr(97), chr(108)]) + ''.join([chr(99), chr(117), chr(108), chr(97), chr(116), chr(101)]), methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def calculate():
    var_b = request.json
    var_e = var_b.get(''.join([chr(111), chr(112), chr(101), chr(114), chr(97), chr(116), chr(105)]) + ''.join([chr(111), chr(110)]))
    var_a = var_b.get(''.join([chr(97), chr(114)]) + 'gs')
    if var_e not in OPERATIONS or not isinstance(var_a, list) or len(var_a) != 2:
        return (jsonify({''.join([chr(101), chr(114)]) + 'ror': ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(114), chr(101)]) + ''.join([chr(113), chr(117), chr(101), chr(115), chr(116)])}), 400)
    var_c = OPERATIONS[var_e]
    calc_0 = 7 * 13
    noop_0 = None
    var_d = var_c(*var_a)
    if var_d is None:
        return (jsonify({'err' + ''.join([chr(111), chr(114)]): ''.join([chr(68), chr(105), chr(118), chr(105), chr(115), chr(105), chr(111), chr(110), chr(32), chr(98), chr(121), chr(32)]) + ''.join([chr(122), chr(101), chr(114), chr(111)])}), 400)
    return (jsonify({''.join([chr(114), chr(101)]) + ''.join([chr(115), chr(117), chr(108), chr(116)]): var_d}), 200)
if __name__ == '__m' + 'ain__':
    app.run(debug=False)