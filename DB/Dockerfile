# Use official PostgreSQL image as base
FROM postgres:16-alpine

# Set environment variables for PostgreSQL
ENV POSTGRES_USER=myuser
ENV POSTGRES_PASSWORD=mypassword
ENV POSTGRES_DB=mydatabase

# Expose PostgreSQL port
EXPOSE 5432

# Volume for persistent data
VOLUME ["/var/lib/postgresql/data"]

# The base image already has the CMD to start PostgreSQL
# CMD ["postgres"]