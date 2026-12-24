from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    try:
        command = request.json['command']
        subprocess.run(shlex.split(command), check=True)
        return jsonify({'status': 'success'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': 'command failed'}), 500

if __name__ == '__main__':
    app.run(debug=False)
