from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    command = request.json.get('command', '')
    try:
        result = subprocess.run(shlex.split(command), check=True, capture_output=True, text=True)
        return jsonify({'output': result.stdout})
    except subprocess.CalledProcessError as e:
        return jsonify({'error': str(e.output)}), 400

if __name__ == '__main__':
    app.run(debug=True)
