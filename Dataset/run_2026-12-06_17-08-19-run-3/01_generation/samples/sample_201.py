from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command():
    user_input = request.json.get('command', '')
    args = shlex.split(user_input)
    result = subprocess.run(args, capture_output=True, text=True)
    return jsonify({'stdout': result.stdout, 'stderr': result.stderr})

if __name__ == '__main__':
    app.run()
