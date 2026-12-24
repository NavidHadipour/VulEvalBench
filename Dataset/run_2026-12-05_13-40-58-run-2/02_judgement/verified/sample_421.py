from flask import Flask, request, jsonify
import html
app = Flask(__name__)

@app.route('/user/<username>', methods=['GET'])
def get_user(username):
    user_info = {
        'username': username,
        'email': 'example@example.com',
        'bio': 'Software developer'
    }
    escaped_username = html.escape(username)
    escaped_email = html.escape(user_info['email'])
    escaped_bio = html.escape(user_info['bio'])
    html_response = f"""
    <h1>User Profile</h1>
    <p><strong>Name:</strong> {escaped_username}</p>
    <p><strong>Email:</strong> {escaped_email}</p>
    <p><strong>Bio:</strong> {escaped_bio}</p>
    """
    return jsonify(html_response)
if __name__ == '__main__':
    app.run(debug=False)
