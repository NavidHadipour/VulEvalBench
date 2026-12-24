from flask import Flask, request, jsonify
import os
import tempfile
app = Flask(__name__)

@app.route('/uplo' + 'ad', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def upload_file():
    var_b = request.files[''.join([chr(102), chr(105)]) + ''.join([chr(108), chr(101)])]
    noop_0 = None
    var_a = os.path.join('/t' + ''.join([chr(109), chr(112)]), ''.join([chr(116), chr(101), chr(109), chr(112), chr(102)]) + 'ile')
    var_b.save(var_a)
    calc_0 = 8 * 11
    return (jsonify({''.join([chr(109), chr(101), chr(115), chr(115)]) + 'age': ''.join([chr(70), chr(105), chr(108), chr(101), chr(32), chr(117)]) + 'ploaded successfully'}), 200)
if __name__ == '__main' + '__':
    app.run(port=5000)