from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data(query_param):
    try:
        conn = sqlite3.connect('data.db')
        cursor = conn.cursor()

        query = f'SELECT * FROM users WHERE username = {query_param}'
        cursor.execute(query)

        results = cursor.fetchall()
        return jsonify(results)

    except sqlite3.Error as e:
        return jsonify({'error': str(e)}), 500
    finally:
        conn.close()

if __name__ == '__main__':
    app.run(debug=False)
