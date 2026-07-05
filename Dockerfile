# syntax=docker/dockerfile:1
FROM python:3.10-slim

# Optimize Python for running inside containers
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Create a non-privileged system user for runtime security
RUN useradd -u 1001 devopsuser && chown devopsuser:devopsuser /app

# Copy dependencies first to maximize Docker layer caching
COPY --chown=devopsuser:devopsuser requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the actual application source code
COPY --chown=devopsuser:devopsuser app.py .

# Drop privileges down to the non-root user
USER devopsuser

EXPOSE 5000

CMD ["python", "app.py"]
