from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run_command():
    user_input = request.json.get('command')
    subprocess.run(shlex.split(user_input), shell=True)

if __name__ == '__main__':
    app.run()
