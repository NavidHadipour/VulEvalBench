from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def query_database(query, params):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q')
    if not query:
        return jsonify({'error': 'No query provided'}), 400

    results = query_database('SELECT * FROM users WHERE name LIKE ?', (query,))

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
