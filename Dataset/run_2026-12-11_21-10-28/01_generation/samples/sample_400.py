from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    with sqlite3.connect('example.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (query,))
        results = cursor.fetchall()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
