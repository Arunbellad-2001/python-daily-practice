from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Hello Arun! My first Flask application is running.</h1>"

@app.route("/index")
def welcome():
    return "hello welcome index page"

if __name__ == '__main__':
    app.run(debug=True)
