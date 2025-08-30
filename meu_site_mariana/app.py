
from flask import Flask, render_template
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("home.html")
@app.route("/mariana")
def mariana():
    return render_template("mariana.html")
if __name__ == "__main__":
    app.run(debug=True)
