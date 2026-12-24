from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data(query_string):
    if not query_string:
        return jsonify({'error': 'No query string provided'}), 400

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    sql = 'SELECT * FROM users WHERE username = ?'

    cursor.execute(sql, (query_string,))

    rows = cursor.fetchall()

    conn.close()

    return jsonify(rows)

if __name__ == '__main__':
    app.run(debug=False)
