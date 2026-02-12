FROM python:3.11-slim

# Install Apache
RUN apt-get update && \
    apt-get install -y apache2 apache2-utils && \
    apt-get clean

# Enable proxy modules
RUN a2enmod proxy proxy_http

# Set working directory
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app.py .

# Copy Apache config
COPY apache.conf /etc/apache2/sites-enabled/000-default.conf

# Expose Apache port
EXPOSE 80

# Start both Apache and Python app
CMD python app.py & apachectl -D FOREGROUND
