# Flask Task API

A small **Flask REST API**, containerized with Docker.
This project was built to practice Flask and Docker workflows.

---

## Goal
- Learn **Flask basics** -> implement a simple REST API ('/tasks' endpoint returning dummy JSON data).
- Learn to **containerize** apps with Docker: images, containers, volumes, and ports.
- Apply:
  - `requirements.txt` for dependencies
  - `.dockerignore` to keep images slim
  - Caching layers in Docker builds
  - Using slim base images

---

## Prerequisites
- [Docker](https://docs.docker.com/get-docker/) installed and running
- (Optional) [Python 3.11](https://www.python.org/downloads/) if you want to run Flask locally outside Docker

---

## Running the App

### 1. Build the Docker image

```bash
docker build -t flask-tasks .
docker run -dp 5000:5000 flask-tasks
```
The Flask app should now be available at (http://localhost:5000/tasks)

### Expected Response

![image](https://github.com/user-attachments/assets/74e19b9b-c838-4aff-b12e-9b925edfe5ef)

---
### What I Learned

- How to set up a simple Flask API
- Writing a requirements.txt for dependency management
- Building, tagging, and runnind Docker images/containers
- mapping container ports to host (-p 5000:5000)
- using .dockerignore and slim base images to keep Docker builds efficient
