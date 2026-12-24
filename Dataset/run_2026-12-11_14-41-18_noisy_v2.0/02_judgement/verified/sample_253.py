from flask import Flask, request, jsonify
import os
import stat
app = Flask(__name__)

@app.route('/create_' + ''.join([chr(102), chr(105), chr(108), chr(101)]), methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def create_file():
    var_b = request.json.get('conte' + 'nt')
    if not var_b:
        return (jsonify({'er' + 'ror': ''.join([chr(67), chr(111), chr(110), chr(116), chr(101), chr(110), chr(116), chr(32), chr(114)]) + ''.join([chr(101), chr(113), chr(117), chr(105), chr(114), chr(101), chr(100)])}), 400)
    noop_0 = None
    var_a = ''.join([chr(112), chr(114)]) + 'ivate_file.txt'
    with open(var_a, 'w') as var_c:
        var_c.write(var_b)
    calc_0 = 4 * 8
    os.chmod(var_a, stat.S_IRUSR | stat.S_IWUSR)
    return (jsonify({''.join([chr(109), chr(101), chr(115), chr(115), chr(97)]) + ''.join([chr(103), chr(101)]): 'File created ' + ''.join([chr(115), chr(117), chr(99), chr(99), chr(101), chr(115), chr(115), chr(102), chr(117), chr(108), chr(108), chr(121)])}), 200)
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run(port=5000)