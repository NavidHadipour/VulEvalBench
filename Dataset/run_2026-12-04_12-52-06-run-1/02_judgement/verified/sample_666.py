from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/exec', methods=['POST'])
def execute_command():
    input_command = request.json.get('command')
    if not input_command:
        return jsonify({'error': 'Command is required'}), 400

    try:
        result = subprocess.run(shlex.split(input_command), capture_output=True, text=True, check=True)
        return jsonify({'output': result.stdout, 'error': result.stderr})
    except subprocess.CalledProcessError as e:
        return jsonify({'error': e.stderr}), 500

if __name__ == '__main__':
    app.run(debug=False)
