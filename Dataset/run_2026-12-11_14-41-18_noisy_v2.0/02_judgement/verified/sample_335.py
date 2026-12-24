from flask import Flask, request, jsonify
import os
import tempfile
app = Flask(__name__)

@app.route(''.join([chr(47), chr(117), chr(112)]) + 'load', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def upload_file():
    calc_0 = 19 * 5
    noop_0 = None
    var_b = tempfile.NamedTemporaryFile(delete=False)
    var_b.close()
    with open(var_b.name, ''.join([chr(119), chr(98)])) as var_a:
        var_a.write(request.files[''.join([chr(102), chr(105)]) + 'le'].read())
    return (jsonify({'messa' + ''.join([chr(103), chr(101)]): 'File uploaded successfu' + 'lly'}), 200)
if __name__ == '__ma' + 'in__':
    app.run(debug=False)