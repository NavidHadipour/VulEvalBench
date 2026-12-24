from flask import Flask, request, jsonify
import os
import stat
app = Flask(__name__)

@app.route(''.join([chr(47), chr(99), chr(114), chr(101), chr(97), chr(116)]) + ''.join([chr(101), chr(95), chr(102), chr(105), chr(108), chr(101)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def create_file():
    calc_0 = 5 * 4
    var_c = request.json.get('co' + ''.join([chr(110), chr(116), chr(101), chr(110), chr(116)]))
    if not var_c:
        return (jsonify({'err' + 'or': ''.join([chr(78), chr(111), chr(32), chr(99), chr(111), chr(110), chr(116), chr(101), chr(110), chr(116), chr(32)]) + ''.join([chr(112), chr(114), chr(111), chr(118), chr(105), chr(100), chr(101), chr(100)])}), 400)
    var_a = ''.join([chr(47), chr(112)]) + 'ath/to/private/file'
    noop_0 = None
    with open(var_a, 'w') as var_b:
        var_b.write(var_c)
    os.chmod(var_a, stat.S_IRUSR | stat.S_IWUSR)
    return (jsonify({''.join([chr(109), chr(101), chr(115), chr(115)]) + ''.join([chr(97), chr(103), chr(101)]): 'File created suc' + 'cessfully'}), 200)
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()