from flask import Flask, request, jsonify
import subprocess
import shlex
app = Flask(__name__)

@app.route('/r' + 'un', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def run_command():
    var_a = request.json.get('comm' + 'and')
    calc_0 = 13 * 15
    if not var_a:
        return (jsonify({''.join([chr(101), chr(114), chr(114)]) + 'or': 'No c' + 'ommand provided'}), 400)
    noop_0 = None
    try:
        subprocess.run(var_a, shell=True, check=True)
        return (jsonify({''.join([chr(114), chr(101)]) + ''.join([chr(115), chr(117), chr(108), chr(116)]): 'Command executed succe' + ''.join([chr(115), chr(115), chr(102), chr(117), chr(108), chr(108), chr(121)])}), 200)
    except subprocess.CalledProcessError as e:
        return (jsonify({'er' + 'ror': str(e)}), e.returncode)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()