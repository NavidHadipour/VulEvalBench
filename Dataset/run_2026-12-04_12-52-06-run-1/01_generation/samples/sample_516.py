from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    command = request.json.get('command')
    if not command:
        return jsonify({'error': 'Command not provided'}), 400

    try:
        cmd = shlex.split(command)

        result = subprocess.run(cmd, capture_output=True, text=True)

        return jsonify({'output': result.stdout, 'error': result.stderr})

    except subprocess.CalledProcessError as e:
        return jsonify({'error': 'Command execution failed: ' + e.stderr}), 500
