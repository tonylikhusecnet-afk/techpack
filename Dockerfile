FROM python:3.9-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies (OpenCV libs and CJK Fonts)
# Note: libgl1-mesa-glx is obsolete in newer Debian versions, replaced by libgl1
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    fonts-noto-cjk \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

# Pre-download EasyOCR models to prevent timeout on first request
RUN python -c "import easyocr; easyocr.Reader(['en'], gpu=False)"

# Copy application code
COPY . .

# Ensure fonts directory exists
RUN mkdir -p /app/fonts

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
