from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello! This is my Project on Flask app."

@app.route('/about')
def about():
    return "About page: Learning Flask + Docker steps by step."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
