Github Actions-Docker on AWS Lambda

CI/CD status:

-PROD: ![CI/CD Status](https://github.com/Farxod-Muslimov/project1/actions/workflows/main.yml/badge.svg?branch=main)
-DEV: ![CI/CD Status](https://github.com/Farxod-Muslimov/project1/actions/workflows/main.yml/badge.svg?branch=dev)

```
1. Technologies Used

- GitHub Actions
- Docker
- Amazon ECR
- AWS Lambda
- Python
- AWS OIDC (OpenID Connect)

2. Security

AWS OIDC (OpenID Connect) is used to authenticate GitHub Actions with AWS, eliminating the need 
to store long-lived AWS Access Keys and Secret Keys in GitHub Secrets.

3. Project Structure

├── Docker image
│   ├── Dockerfile
│   ├── lambda_function.py
│   └── requirements.txt

4. Environments

Environment      Branch      CI/CD Status
DEV              dev         Passing
PROD             main        Passing

5. Project Workflow

Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    +---- Validate AWS Credentials
    |
    +---- Build Docker Image
    |
    +---- Push Docker Image to Amazon ECR
    |
    +---- Deploy to DEV
    |         |
    |         v
    |      AWS Lambda (DEV)
    |
    +---- Deploy to PROD
              |
              v
           AWS Lambda (PROD)
    |
    v
Workflow Completed
```
