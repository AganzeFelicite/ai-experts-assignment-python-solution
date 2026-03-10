# Minimal Dockerfile for running the test suite in CI-style
FROM python:3.10-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1

# Copy only requirements first for better layer caching
COPY requirements.txt ./

# Install pinned dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project
COPY . .

# Run tests by default
CMD ["python", "-m", "pytest", "-v"]
