from flask import Flask, request, jsonify
import ast
app = Flask(__name__)

@app.route(''.join([chr(47), chr(101), chr(118)]) + 'al', methods=['PO' + 'ST'])
def eval_expression():
    calc_0 = 17 * 17
    noop_0 = None
    var_a = request.get_json().get('exp' + 'ression', '')
    try:
        var_c = ast.parse(var_a, mode='ev' + ''.join([chr(97), chr(108)]))
        var_b = eval(compile(var_c, filename='<as' + ''.join([chr(116), chr(62)]), mode='ev' + ''.join([chr(97), chr(108)])))
        return (jsonify({''.join([chr(114), chr(101), chr(115)]) + ''.join([chr(117), chr(108), chr(116)]): var_b}), 200)
    except Exception as e:
        return (jsonify({'er' + ''.join([chr(114), chr(111), chr(114)]): str(e)}), 400)
if __name__ == '__' + 'main__':
    app.run()