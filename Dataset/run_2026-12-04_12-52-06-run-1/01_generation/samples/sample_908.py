from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    input_data = request.json
    if 'command' not in input_data:
        return jsonify({'error': 'Command not provided'}), 400

    command = input_data['command']
    if not isinstance(command, list):
        command = shlex.split(command)

    try:
        output = subprocess.run(command, check=True, capture_output=True, text=True)
        return jsonify({'output': output.stdout})
    except subprocess.CalledProcessError as e:
        return jsonify({'error': 'Command execution failed: ' + e.stderr}), 500

if __name__ == '__main__':
    app.run(debug=False)
