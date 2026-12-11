FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY src/ ./src/
ENTRYPOINT ["python", "/app/src/pipeline.py"]
