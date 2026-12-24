from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run_command():
    command = request.json.get('command')
    if not command:
        return jsonify({'error': 'No command provided'}), 400

    args = shlex.split(command)
    result = subprocess.run(args, capture_output=True, text=True, check=False)
    return jsonify({'stdout': result.stdout, 'stderr': result.stderr}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
