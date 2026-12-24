from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    try:
        command = request.json.get('command')
        if command:
            sanitized_command = shlex.quote(command)
            result = subprocess.run(sanitized_command, shell=True, capture_output=True, text=True)
            return jsonify({'stdout': result.stdout, 'stderr': result.stderr})
        else:
            return jsonify({'error': 'No command provided'}), 400
    except Exception as e:
        return jsonify({'error': 'An error occurred'}), 500

if __name__ == '__main__':
    app.run(debug=False)
