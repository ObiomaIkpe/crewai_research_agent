# Use a Python base image
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# Copy the requirements file and install dependencies
# Note: This uses your requirements.txt file which now has all the needed packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code and the .env file
COPY . .

# Expose the port where FastAPI runs
EXPOSE 8000

# Command to run the Uvicorn server (main:app is from main.py, app=FastAPI instance)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]