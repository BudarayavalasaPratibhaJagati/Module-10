# FastAPI Secure User Model

## Run locally
uvicorn app.main:app --reload

## Run tests
pytest

## Docker
docker build -t fastapi-secure-user .
docker run -p 8000:8000 fastapi-secure-user

## CI/CD
On every push to `main`, GitHub Actions runs tests and (on success) builds & pushes the image to Docker Hub.
