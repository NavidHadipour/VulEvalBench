from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run_command():
    command = request.json.get('command', '')
    safe_command = shlex.quote(command)
    result = subprocess.run(safe_command, shell=True, check=True, text=True, capture_output=True)
    return jsonify(result.stdout)

if __name__ == '__main__':
    app.run()
