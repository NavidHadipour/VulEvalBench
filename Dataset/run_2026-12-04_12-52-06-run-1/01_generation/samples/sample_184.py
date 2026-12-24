from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    data = request.get_json()
    command = data.get('command', '')

    if not command or not all(c.isalnum() or c.isspace() for c in command):
        return jsonify({'error': 'Invalid command'}), 400

    try:
        parsed_command = shlex.split(command)

        result = subprocess.run(parsed_command, check=True, capture_output=True, text=True)

        return jsonify({'output': result.stdout})

    except subprocess.CalledProcessError as e:
        return jsonify({'error': e.stderr}), 500

if __name__ == '__main__':
    app.run(debug=False)
