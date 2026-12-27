FROM python:3.12-alpine
WORKDIR /app
RUN pip install --no-cache-dir flask==3.1.2 redis==6.4.0
COPY votes.py results.py ./
EXPOSE 5000
CMD ["python", "votes.py"]
