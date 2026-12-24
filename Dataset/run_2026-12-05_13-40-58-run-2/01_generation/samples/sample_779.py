from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_param():
    untrusted_input = request.args.get('search', '')
    safe_input = html.escape(untrusted_input)
    return jsonify({'result': f'Searching for: {safe_input}'})
