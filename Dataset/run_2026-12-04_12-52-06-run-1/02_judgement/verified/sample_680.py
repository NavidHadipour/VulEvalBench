from flask import Flask, request, jsonify
import subprocess
import shlex

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query():
    user_input = request.args.get('query')
    if not user_input:
        return jsonify({'error': 'No query provided'}), 400

    try:
        args = ['echo', user_input]
        result = subprocess.run(args, check=True, capture_output=True, text=True)
        return jsonify({'result': result.stdout.strip()})

    except subprocess.CalledProcessError as e:
        return jsonify({'error': 'Query failed'}), 500

if __name__ == '__main__':
    app.run(debug=False)
