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

        if any(c in ('|', '&', ';', '||', '&&', '>', '<', '2>&1', '2>', '1>', '1>&2') for c in command):
            return jsonify({'error': 'Invalid command'}), 400

        result = subprocess.run(shlex.split(command), capture_output=True, text=True, check=True)

        return jsonify({'output': result.stdout.strip()})

    except subprocess.CalledProcessError as e:
        return jsonify({'error': f'Command execution failed: {e.stderr.strip()}'})

if __name__ == '__main__':
    app.run(debug=False)
