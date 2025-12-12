FROM python:3.12-slim
RUN useradd -m appuser
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app

# Give appuser permission to write in /app
RUN chown -R appuser:appuser /app

ENV PYTHONUNBUFFERED=1
ENV PORT=8001
EXPOSE 8001
USER appuser
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]

