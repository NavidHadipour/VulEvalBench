from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run_command():
    command = request.json.get('command')
    if not command:
        return jsonify({'error': 'No command provided'}), 400

    try:
        subprocess.run(command, shell=True, check=True)
        return jsonify({'result': 'Command executed successfully'}), 200
    except subprocess.CalledProcessError as e:
        return jsonify({'error': str(e)}), e.returncode

if __name__ == '__main__':
    app.run()
