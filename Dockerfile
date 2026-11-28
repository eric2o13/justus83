FROM python:3-alpine
WORKDIR /app
COPY server.py index.html routes.js ./
EXPOSE 8000
CMD ["python", "server.py"]
