from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data():
    try:
        user_input = request.args.get('user_input', '')

        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()

        query = 'SELECT * FROM users WHERE username = ?'
        cursor.execute(query, (user_input,))

        results = cursor.fetchall()

        response = {'results': [{'username': row[0], 'email': row[1]} for row in results]}

        conn.close()

        return jsonify(response)

    except sqlite3.Error as e:
        return jsonify({'error': 'Database error'}), 500

if __name__ == '__main__':
    app.run(debug=False)
