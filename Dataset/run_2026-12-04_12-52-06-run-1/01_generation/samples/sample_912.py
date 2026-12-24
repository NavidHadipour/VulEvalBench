from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run_command():
    command = request.json.get('command', '')
    result = subprocess.run(shlex.split(command), capture_output=True, text=True)
    return jsonify({'stdout': result.stdout, 'stderr': result.stderr})

if __name__ == '__main__':
    app.run(debug=False)
