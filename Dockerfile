FROM python:3.11-alpine
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ ./app/
EXPOSE 3000
RUN adduser -D appuser
USER appuser
CMD ["gunicorn", "--bind", "0.0.0.0:3000", "--workers", "2", "app.main:app"]
