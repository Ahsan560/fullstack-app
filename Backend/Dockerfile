# Dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Set environment variable for database connection
ENV DATABASE_URL=postgresql://myuser:mypassword@postgres_db:5432/mydatabase

# Expose port
EXPOSE 5000

# Run the application
CMD ["python", "application.py"]