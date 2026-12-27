# Quick Poll

Click a drink to vote. Each click counts as a vote.

## Run with Docker Compose

From the quickpoll directory, run `docker compose up -d --build` and open
http://127.0.0.1:8081. Compose creates its own network and Redis volume,
so this poll starts separately from the manual setup on port 8080.
Use `docker compose ps` to check status and `docker compose down` to
remove the containers while keeping the votes.

## Run manually on http://127.0.0.1:8080

| Container | Role |
| --- | --- |
| poll-web | Nginx serves the page and forwards API requests |
| poll-votes | Flask handles POST /api/vote/tea and /api/vote/coffee |
| poll-results | Flask returns both counts at GET /api/results |
| poll-db | Redis stores counts in the quickpoll-data volume |

Both Python services use the same image. The second overrides the default command.
Containers use their names as hostnames on the quickpoll network.
Only Nginx publishes a host port. This demo uses Flask's development server.

## First launch

Run once in PowerShell from the quickpoll directory with Docker Desktop running.

```powershell
docker build -t quickpoll-api ./backend
docker build -t quickpoll-web ./frontend
docker network create quickpoll
docker volume create quickpoll-data
docker run -d --name poll-db --network quickpoll -v quickpoll-data:/data redis:7-alpine redis-server --appendonly yes
docker run -d --name poll-votes --network quickpoll quickpoll-api
docker run -d --name poll-results --network quickpoll quickpoll-api python results.py
docker run -d --name poll-web --network quickpoll -p 127.0.0.1:8080:80 quickpoll-web
```

## Inspect the running app

```powershell
docker ps --filter network=quickpoll
Invoke-RestMethod http://127.0.0.1:8080/api/results
docker exec poll-db redis-cli HGETALL votes
docker logs poll-votes
docker exec -it poll-web sh
```

Type `exit` to leave the shell.

## Stop and start again

```powershell
docker stop poll-web poll-results poll-votes poll-db
docker start poll-db poll-votes poll-results poll-web
```
