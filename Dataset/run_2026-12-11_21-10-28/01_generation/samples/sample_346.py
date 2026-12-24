from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def search(query):
    user_input = request.args.get('query')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE name LIKE ?', (user_input,))
    results = cursor.fetchall()

    conn.close()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
