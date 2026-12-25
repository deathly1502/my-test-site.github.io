from shlex import split

from flask import Flask
app = Flask(__name__)
@app.route("/")
def hello():
    return["Hello Mom!","Look what I did!","I love you!","=>"]


if __name__ == "__main__":
    app.run(debug=True)

