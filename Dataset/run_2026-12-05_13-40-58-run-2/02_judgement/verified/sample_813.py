from flask import Flask, request, jsonify
import sqlite3
def execute_query():
    app = Flask(__name__)
    app.secret_key = 'your_secret_key'
    @app.route('/query', methods=['GET'])
    def query_data():
        user_input = request.args.get('user_input')
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        sql = 'SELECT * FROM users WHERE username = ?'
        cursor.execute(sql, (user_input,))
        results = cursor.fetchall()
        conn.close()
        return jsonify(results)
    app.run(debug=False)
execute_query()
