from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    try:
        command = request.json['command']

        args = shlex.split(command)

        result = subprocess.run(args, capture_output=True, text=True, check=True)

        return jsonify({'output': result.stdout, 'error': result.stderr})

    except (ValueError, subprocess.CalledProcessError) as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
