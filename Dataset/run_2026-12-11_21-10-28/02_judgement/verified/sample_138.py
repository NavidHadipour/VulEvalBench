from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data():
    try:
        user_id = request.args.get('id', default=0, type=int)
        query = 'SELECT * FROM users WHERE id = ?'
        with sqlite3.connect('example.db') as conn:
            cursor = conn.cursor()
            cursor.execute(query, (user_id,))
            results = cursor.fetchall()
        return jsonify(results)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
