# --- Stage 1: Build React app ---
FROM node:18-alpine AS build

# Set working directory
WORKDIR /app

# Set environment variable for React build
ENV REACT_APP_API_URL=http://localhost:5000/api/texts

# Copy package files and install dependencies
COPY package*.json ./
RUN npm install --omit=dev

# Copy the rest of the project files
COPY . .

# Build the React app for production
RUN npm run build

# --- Stage 2: Serve with NGINX ---
FROM nginx:stable-alpine

# Copy built files from previous stage
COPY --from=build /app/build /usr/share/nginx/html

# Copy a custom nginx.conf (optional, for rewrites or routing)
# COPY nginx.conf /etc/nginx/conf.d/default.conf

# Expose port 80
EXPOSE 80

# Start NGINX
CMD ["nginx", "-g", "daemon off;"]

