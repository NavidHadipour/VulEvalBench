from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_db():
    query = request.args.get('query')
    db = sqlite3.connect('example.db')
    cursor = db.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    db.close()
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
