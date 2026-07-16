from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(status="ok", framework="Flask", powered_by="Alkimist")


@app.get("/up")
def up():
    return "ok"
