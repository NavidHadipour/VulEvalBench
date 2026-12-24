from flask import Flask, request, jsonify
import os
import tempfile
app = Flask(__name__)

@app.route(''.join([chr(47), chr(117), chr(112)]) + ''.join([chr(108), chr(111), chr(97), chr(100)]), methods=[''.join([chr(80), chr(79)]) + 'ST'])
def upload_file():
    var_a = request.files['fi' + 'le']
    var_b = os.path.join(tempfile.gettempdir(), 'tempf' + 'ile')
    noop_0 = None
    calc_0 = 20 * 10
    var_a.save(var_b)
    return (jsonify({''.join([chr(109), chr(101), chr(115), chr(115)]) + ''.join([chr(97), chr(103), chr(101)]): 'File upload' + 'ed successfully'}), 200)
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    app.run()