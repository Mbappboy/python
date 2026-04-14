from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)
DB_FILE = 'users.json'

def load_users():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r') as f:
            return json.load(f)
    return {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    users = load_users()
    username = data.get('username')
    password = data.get('password')

    if username in users:
        if users[username] == password:
            return jsonify({"message": f"Welcome back, {username}!"})
        return jsonify({"message": "Incorrect password!"}), 401
    else:
        users[username] = password
        with open(DB_FILE, 'w') as f:
            json.dump(users, f, indent=4)
        return jsonify({"message": f"Account created for {username}!"})

if __name__ == '__main__':
    app.run(debug=True)
