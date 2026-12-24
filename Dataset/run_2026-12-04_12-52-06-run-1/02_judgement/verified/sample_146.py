from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    try:
        command = request.json.get('command')
        if not command:
            return jsonify({'error': 'Command is required'}), 400

        result = subprocess.run(shlex.split(command), capture_output=True, text=True)

        return jsonify({'output': result.stdout, 'error': result.stderr}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
