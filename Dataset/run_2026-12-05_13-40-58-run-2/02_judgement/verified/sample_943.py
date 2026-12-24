from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/user', methods=['GET'])
def user_profile(user_id):
    user_id = request.args.get('user_id')
    if not user_id:
        return jsonify({'error': 'User ID is required'}), 400

    user_data = get_user_data(user_id)
    if not user_data:
        return jsonify({'error': 'User not found'}), 404

    user_profile = {
        'username': user_data['username'],
        'email': user_data['email'],
        'bio': user_data['bio']
    }

    escaped_profile = {
        'username': html.escape(user_profile['username']),
        'email': html.escape(user_profile['email']),
        'bio': html.escape(user_profile['bio'])
    }

    return jsonify(escaped_profile)

def get_user_data(user_id):
    user_data = {
        '1': {'username': 'alice', 'email': 'alice@example.com', 'bio': 'A simple user.'},
        '2': {'username': 'bob', 'email': 'bob@example.com', 'bio': 'Another user.'}
    }

    return user_data.get(user_id)

if __name__ == '__main__':
    app.run(debug=False)
