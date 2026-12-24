from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    db = sqlite3.connect('database.db')
    cursor = db.cursor()
    cursor.execute(f'SELECT * FROM users WHERE name LIKE ?', (query + '%',))
    results = cursor.fetchall()
    db.close()
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
