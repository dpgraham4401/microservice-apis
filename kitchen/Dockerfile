# Dockerfile for kitchen Flask service
FROM python:3.13-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r pyproject.toml
EXPOSE 5000
CMD ["python", "app.py"]

