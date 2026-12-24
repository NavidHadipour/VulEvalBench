from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    input_command = request.json.get('command')
    if not input_command:
        return jsonify({'error': 'No command provided'}), 400

    constructed_command = shlex.split(input_command)

    try:
        result = subprocess.run(constructed_command, capture_output=True, text=True)

        return jsonify({'stdout': result.stdout, 'stderr': result.stderr}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': f'Command execution failed: {e}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
