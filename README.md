

\# Flask CI/CD Pipeline Assignment



\## Author

Avinash Darekar



\## Course

Hero Vired - DevOps



\## Objective

Build an automated CI/CD pipeline using GitHub Actions,

Python Flask, Pytest, Docker, AWS ECR and AWS EC2.



\## Technologies Used

\- Python Flask

\- Pytest

\- Docker

\- GitHub Actions

\- Amazon ECR

\- Amazon EC2

\- SMTP Email Notifications



\## Install Dependencies

python -m pip install -r requirements.txt



\## Run Application

python app.py



\## Execute Tests

python -m pytest -v



\## Build Docker Image

docker build -t flask-cicd-app:v1 .



\## Run Docker Container

docker run -d --name flask-container -p 5000:5000 flask-cicd-app:v1



\## Health Check

http://localhost:5000/health



\## Test Results

All four automated test cases passed.

Docker container deployment successful.

Health check returned HTTP 200 OK.



\## Project Status

\- Flask Application: Completed

\- Automated Testing: Completed

\- Docker Configuration: Completed

\- AWS Integration: Pending

\- CI/CD Pipeline: Pending



