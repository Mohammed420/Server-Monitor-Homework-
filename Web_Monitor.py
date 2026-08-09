from flask import Flask

app = Flask(__name__)

@app.route("/")
def log_on():
    return("Log in")


if __name__ == "__main__":
    app.run()