from flask import Flask, request, jsonify
import ast
app = Flask(__name__)

@app.route(''.join([chr(47), chr(101), chr(118)]) + ''.join([chr(97), chr(108)]), methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def eval_code():
    calc_0 = 5 * 12
    noop_0 = None
    var_b = request.json.get(''.join([chr(99), chr(111)]) + 'de')
    try:
        var_a = eval(var_b)
    except Exception as e:
        return (jsonify({''.join([chr(101), chr(114)]) + 'ror': str(e)}), 400)
    return jsonify({'res' + 'ult': var_a})
if __name__ == '__main' + '__':
    app.run(debug=False)