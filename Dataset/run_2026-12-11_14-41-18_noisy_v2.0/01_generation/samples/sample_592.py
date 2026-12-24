from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route(''.join([chr(47), chr(101)]) + 'cho', methods=['PO' + ''.join([chr(83), chr(84)])])
def echo():
    var_a = request.form.get(''.join([chr(116), chr(101)]) + 'xt', '')
    var_b = html.escape(var_a)
    calc_0 = 4 * 18
    noop_0 = None
    return jsonify({''.join([chr(101), chr(99), chr(104), chr(111)]) + 'ed': var_b})
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    app.run()