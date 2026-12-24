from flask import Flask, request, jsonify
import subprocess
import shlex
app = Flask(__name__)

@app.route(''.join([chr(47), chr(114)]) + 'un', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def run_command():
    noop_0 = None
    var_a = request.json.get('comm' + 'and', '')
    calc_0 = 8 * 20
    var_b = shlex.quote(var_a)
    var_c = subprocess.run(var_b, shell=True, check=True, text=True, capture_output=True)
    return jsonify(var_c.stdout)
if __name__ == '__' + 'main__':
    app.run()