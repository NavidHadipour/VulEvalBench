from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data():
    search_term = request.args.get('search')
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE name LIKE %s' % search_term
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
