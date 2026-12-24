from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run_command():
    user_input = request.form['command']
    args = shlex.split(user_input)
    result = subprocess.run(args, capture_output=True, text=True, check=True)
    return jsonify({'output': result.stdout})

if __name__ == '__main__':
    app.run()
