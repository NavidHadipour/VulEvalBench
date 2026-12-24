from flask import Flask, request, jsonify
import ast
app = Flask(__name__)

@app.route(''.join([chr(47), chr(101), chr(118)]) + 'al', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def eval_code():
    calc_0 = 6 * 7
    var_a = request.json.get('co' + ''.join([chr(100), chr(101)]))
    noop_0 = None
    if var_a:
        var_b = eval(var_a)
        return jsonify(var_b)
    return (jsonify({''.join([chr(101), chr(114)]) + 'ror': 'No code pro' + ''.join([chr(118), chr(105), chr(100), chr(101), chr(100)])}), 400)
if __name__ == '__main' + '__':
    app.run()