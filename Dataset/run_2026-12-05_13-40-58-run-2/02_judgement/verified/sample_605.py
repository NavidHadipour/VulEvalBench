from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query')
    if query:
        escaped_query = html.escape(query)
        return jsonify({'results': [f'Found: {escaped_query}']})
    else:
        return jsonify({'error': 'No query provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
