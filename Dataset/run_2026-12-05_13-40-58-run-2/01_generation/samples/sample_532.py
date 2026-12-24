from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_database():
    query = request.args.get('query')
    if query is None:
        return jsonify({'error': 'No query provided'}), 400

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()

    return jsonify({'results': results})

if __name__ == '__main__':
    app.run(debug=False)
