FROM python:3.12-slim

WORKDIR /app

# Copy main app files
COPY app.py requirements.txt ./

# Copy templates folder correctly
COPY templates ./templates

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000

CMD ["python", "app.py"]
