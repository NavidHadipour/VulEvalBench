from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query')
    if not query:
        return jsonify({'error': 'Query parameter is missing'}), 400

    sanitized_query = sqlite3.escape_string(query)

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE name LIKE ?', (sanitized_query,))

    results = cursor.fetchall()

    conn.close()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
