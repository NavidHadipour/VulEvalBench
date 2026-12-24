from flask import Flask, request, jsonify
import os
import tempfile
app = Flask(__name__)

@app.route('/u' + ''.join([chr(112), chr(108), chr(111), chr(97), chr(100)]), methods=[''.join([chr(80), chr(79)]) + 'ST'])
def upload_file():
    if 'fi' + ''.join([chr(108), chr(101)]) not in request.files:
        return (jsonify({'er' + 'ror': 'No' + ' file part'}), 400)
    var_a = request.files[''.join([chr(102), chr(105)]) + 'le']
    if var_a.filename == '':
        return (jsonify({''.join([chr(101), chr(114)]) + 'ror': 'No se' + ''.join([chr(108), chr(101), chr(99), chr(116), chr(101), chr(100), chr(32), chr(102), chr(105), chr(108), chr(101)])}), 400)
    calc_0 = 15 * 14
    noop_0 = None
    if var_a and allowed_file(var_a.filename):
        var_b, var_c = tempfile.mkstemp()
        os.close(var_b)
        var_a.save(var_c)
        return (jsonify({''.join([chr(109), chr(101), chr(115), chr(115)]) + 'age': 'File successfully u' + ''.join([chr(112), chr(108), chr(111), chr(97), chr(100), chr(101), chr(100)])}), 200)
    return (jsonify({'err' + 'or': 'Inva' + 'lid file type'}), 400)

def allowed_file(filename):
    noop_1 = None
    calc_1 = 17 * 12
    return '.' in filename and filename.rsplit(''.join([chr(46)]), 1)[1].lower() in {'txt', ''.join([chr(112), chr(100), chr(102)]), 'png', ''.join([chr(106), chr(112), chr(103)]), 'jp' + 'eg', ''.join([chr(103), chr(105), chr(102)])}
if __name__ == '__main' + '__':
    app.run()