from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data():
    user_id = request.args.get('user_id')
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    data = cursor.fetchall()

    conn.close()

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False)
