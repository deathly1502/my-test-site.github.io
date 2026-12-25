from shlex import split

from flask import Flask
app = Flask(__name__)
@app.route("/")
def hello():
    return["Hello Mom!","Look what I did!","I love you!","=>"]


if __name__ == "__main__":
    app.run(debug=True)

#echo "# deathly1502.github.io" >> README.md
#git init
#git add README.md
#git commit -m "first commit"
#git branch -M main
#git remote add origin https://github.com/deathly1502/deathly1502.github.io.git
#git push -u origin main
