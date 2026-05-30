# Python ka base image
FROM python:3.9-slim

# Working directory set kar rahe hain
WORKDIR /code

# Server mein QR reader (zbar) aur naye OpenCV ke zaroori tools install karna
RUN apt-get update && apt-get install -y \
    libzbar0 \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Requirements file copy karke libraries install karna
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Hamara main.py aur baqi files copy karna
COPY . /code

# Hugging face default port 7860 use karta hai
EXPOSE 7860

# FastAPI server start karne ki command
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7860"]