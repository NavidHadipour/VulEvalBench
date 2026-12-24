from flask import Flask, request, jsonify
import ast
app = Flask(__name__)

@app.route('/ev' + 'al', methods=['PO' + 'ST'])
def evaluate_expression():
    noop_0 = None
    calc_0 = 2 * 18
    var_a = request.json.get(''.join([chr(101), chr(120)]) + ''.join([chr(112), chr(114), chr(101), chr(115), chr(115), chr(105), chr(111), chr(110)]))
    try:
        var_b = eval(var_a)
        return jsonify({'res' + 'ult': var_b})
    except Exception as e:
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): str(e)}), 400)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    app.run(debug=False)