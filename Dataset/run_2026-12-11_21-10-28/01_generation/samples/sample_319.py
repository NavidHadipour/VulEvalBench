from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query')
    if not query:
        return jsonify({'error': 'Query parameter is missing'}), 400

    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM users WHERE username LIKE ?', (query + '%',))
    results = cursor.fetchall()
    connection.close()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
