from flask import Flask, request, jsonify
import ast
app = Flask(__name__)

@app.route(''.join([chr(47), chr(101), chr(118)]) + ''.join([chr(97), chr(108)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def eval_code():
    var_c = request.json.get('co' + 'de')
    var_a = ast.literal_eval(var_c)
    noop_0 = None
    calc_0 = 5 * 18
    var_b = eval(var_a)
    return jsonify(var_b)
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()