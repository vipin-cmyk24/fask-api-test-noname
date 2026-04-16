from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"message": "Hello World"})

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify([
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"}
    ])

@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    return jsonify({"message": "User created", "data": data}), 201

if __name__ == '__main__':
    app.run(debug=True)
