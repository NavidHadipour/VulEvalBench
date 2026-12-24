from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_database():
    query = request.args.get('query', '')
    conn = sqlite3.connect('mydatabase.db')
    cursor = conn.cursor()
    result = cursor.execute(query).fetchall()
    conn.close()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=False)
