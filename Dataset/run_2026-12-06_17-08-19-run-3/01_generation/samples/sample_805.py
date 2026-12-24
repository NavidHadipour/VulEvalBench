from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run_command():
    data = request.get_json()
    command = data.get('command', '')
    if not command:
        return jsonify({'error': 'No command provided'}), 400
    try:
        result = subprocess.run(command.split(), check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=False)
        return jsonify({'output': result.stdout.decode()})
    except subprocess.CalledProcessError as e:
        return jsonify({'error': e.stderr.decode()}), e.returncode

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
