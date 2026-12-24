from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data():
    user_id = request.args.get('user_id', type=int)

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE user_id = ?"

    cursor.execute(query, (user_id,))

    results = cursor.fetchall()

    conn.close()

    data = [dict(zip(cursor.column_names, row)) for row in results]

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False)
