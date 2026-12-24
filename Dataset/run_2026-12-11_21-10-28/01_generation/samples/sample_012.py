from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data():
    user_id = request.args.get('user_id')
    if not user_id:
        return jsonify({'error': 'User ID is required'}), 400

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    results = cursor.fetchall()
    conn.close()
    return jsonify({'users': [dict(row) for row in results]}), 200

if __name__ == '__main__':
    app.run(debug=False)
