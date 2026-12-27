from flask import Flask
from redis import Redis

app = Flask(__name__)
db = Redis(host="poll-db", socket_timeout=2)


@app.get("/api/results")
def results():
    tea, coffee = db.hmget("votes", ["tea", "coffee"])
    return {"tea": int(tea or 0), "coffee": int(coffee or 0)}


if __name__ == "__main__":
    app.run(host="0.0.0.0")
