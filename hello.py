from flask import Flask

app = Flask(__name__)

@app.route("/home")
def home():
    return "<p>Hello, World!</p>"
@app.route("/")
def index():
    return "<p>Hello, World!</p>"
@app.route("/about")
def about():
    return "<p>Hello, World!</p>"
@app.route("/contact")
def contact():
    return "<p>Hello, World!</p>"

if __name__ == "__main__":
    app.run()