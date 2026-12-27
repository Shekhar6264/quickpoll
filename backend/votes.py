from flask import Flask
from redis import Redis

app = Flask(__name__)
db = Redis(host="poll-db", socket_timeout=2)


@app.post("/api/vote/<choice>")
def vote(choice):
    if choice not in ("tea", "coffee"):
        return {"error": "Choose tea or coffee"}, 400
    db.hincrby("votes", choice, 1)
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0")
