from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    try:
        data = request.json['data']
        deserialized_data = pickle.loads(data)
        return jsonify({'result': deserialized_data})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
