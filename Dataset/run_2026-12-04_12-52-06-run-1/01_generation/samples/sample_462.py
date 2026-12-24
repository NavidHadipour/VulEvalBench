from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute_command', methods=['POST'])
def execute_command():
    command = request.json.get('command')
    if not command:
        return jsonify({'error': 'No command provided'}), 400

    if not isinstance(command, str):
        return jsonify({'error': 'Invalid command'}), 400

    try:
        result = subprocess.run(shlex.split(command), shell=False, capture_output=True, text=True)
        return jsonify({'output': result.stdout, 'error': result.stderr})
    except subprocess.CalledProcessError as e:
        return jsonify({'error': f'Command execution failed: {e.stderr}'}), 500

if __name__ == '__main__':
    app.run(debug=False)
