from flask import Flask

app = Flask(__name__)

@app.route("/")

def hello_world():
    return "<p>Hello, Warld!</p>"

@app.route("/hello/")
def hello_world1():
    return "HI , My name is someone."
