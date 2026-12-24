from flask import Flask, request, jsonify
import ast
app = Flask(__name__)
OPERATIONS = {'add': lambda x, y: x + y, ''.join([chr(115), chr(117), chr(98), chr(116)]) + ''.join([chr(114), chr(97), chr(99), chr(116)]): lambda x, y: x - y, ''.join([chr(109), chr(117)]) + 'ltiply': lambda x, y: x * y, ''.join([chr(100), chr(105), chr(118)]) + 'ide': lambda x, y: x / y if y != 0 else 'Error: ' + 'Division by zero'}

@app.route(''.join([chr(47), chr(99), chr(97), chr(108), chr(99), chr(117), chr(108), chr(97)]) + 'te', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def calculate():
    var_c = request.json
    calc_0 = 8 * 8
    var_d = var_c.get('operat' + ''.join([chr(105), chr(111), chr(110)]))
    var_a = var_c.get(''.join([chr(97), chr(114)]) + ''.join([chr(103), chr(115)]), [])
    noop_0 = None
    if var_d not in OPERATIONS:
        return (jsonify({''.join([chr(101), chr(114), chr(114)]) + ''.join([chr(111), chr(114)]): ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(111), chr(112)]) + 'eration'}), 400)
    try:
        var_b = OPERATIONS[var_d](*var_a)
    except (TypeError, ValueError) as e:
        return (jsonify({'err' + ''.join([chr(111), chr(114)]): str(e)}), 400)
    return jsonify({''.join([chr(114), chr(101)]) + 'sult': var_b})
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    app.run()