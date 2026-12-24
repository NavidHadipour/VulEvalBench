from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run_command():
    command = request.json.get('command')
    subprocess.run(command, shell=True, check=True)

if __name__ == '__main__':
    app.run()
