from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/run_command', methods=['POST'])
def run_command():
    user_input = request.json.get('command')
    if user_input:
        try:
            processed_input = shlex.quote(user_input)
            result = subprocess.run(processed_input, shell=True, capture_output=True, text=True)
            return jsonify({'output': result.stdout, 'error': result.stderr})
        except subprocess.CalledProcessError as e:
            return jsonify({'error': 'Command execution failed: ' + str(e)})
    else:
        return jsonify({'error': 'No command provided'})

if __name__ == '__main__':
    app.run(debug=True)
