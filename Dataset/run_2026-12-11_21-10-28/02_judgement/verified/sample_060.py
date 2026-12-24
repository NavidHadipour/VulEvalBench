from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_database(query_string):
    db_path = 'example.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    result = cursor.execute(query_string).fetchall()
    conn.close()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=False)
