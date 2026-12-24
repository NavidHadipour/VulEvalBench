from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = 'example.db'

@app.route('/query', methods=['GET'])
def query_data(query_param):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE username = ?', (query_param,))

    results = cursor.fetchall()

    conn.close()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
