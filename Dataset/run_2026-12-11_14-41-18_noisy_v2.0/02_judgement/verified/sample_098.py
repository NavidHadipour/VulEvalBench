from flask import Flask, request, jsonify
import os
import tempfile
app = Flask(__name__)

@app.route('/upl' + ''.join([chr(111), chr(97), chr(100)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def upload_file():
    var_b = request.files[''.join([chr(102), chr(105)]) + ''.join([chr(108), chr(101)])]
    noop_0 = None
    var_a = tempfile.mktemp('.t' + ''.join([chr(109), chr(112)]), dir=''.join([chr(47), chr(116)]) + ''.join([chr(109), chr(112)]))
    var_b.save(var_a)
    calc_0 = 14 * 11
    return (jsonify({''.join([chr(109), chr(101), chr(115), chr(115)]) + ''.join([chr(97), chr(103), chr(101)]): 'File uploa' + 'ded successfully'}), 200)
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()