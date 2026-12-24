from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])

def execute_command():
    command = request.json.get('command')
    if command:
        result = subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return jsonify(result.stdout), 200
    return jsonify({'error': 'No command provided'}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
