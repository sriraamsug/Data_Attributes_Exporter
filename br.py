from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello_world():
    return jsonify({
        "message": "Hello, World!",
        "status": "success",
        "data": "This is a simple Flask API response"
    })

@app.route('/greet/<name>')
def greet(name):
    return jsonify({
        "message": f"Hello, {name}!",
        "greeting": "Welcome to our API"
    })

@app.route('/numbers')
def get_numbers():
    return jsonify({
        "numbers": [1, 2, 3, 4, 5],
        "total": 5
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)