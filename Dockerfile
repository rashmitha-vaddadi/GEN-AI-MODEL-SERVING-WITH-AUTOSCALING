##base image
FROM python:3.10-slim
#telling the docker image where to WORK
WORKDIR /app
##copying the dependencies into docker images
COPY requirements.txt .
##installing dependencies
RUN pip install --no-cache-dir -r requirements.txt
##copying the application code
COPY app.py .
##exposing the port 
EXPOSE 8000
##defining the command to run the application
CMD ["python3", "-m", "uvicorn", "app:app", "--host=0.0.0.0", "--port=8000"]
