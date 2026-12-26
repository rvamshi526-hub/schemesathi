# SchemeSathi — Automated CI/CD Pipeline on AWS

A containerized Python (Flask + Gunicorn) web application connected to PostgreSQL on AWS RDS, deployed automatically via a Jenkins CI/CD pipeline, Amazon ECR, and Docker on EC2.

## Architecture

```text
GitHub Push (main)
   │
   ▼ (Webhook)
Jenkins Server (EC2 - ap-south-1)
   ├── 1. Checkout code & capture short Git commit SHA
   ├── 2. Build Docker image (Flask + Gunicorn) & push to Amazon ECR (<sha> & latest)
   └── 3. SSH Deploy to App EC2 (key-based auth via sshUserPrivateKey)
            ├── Pull image from Amazon ECR
            ├── Restart container with --env-file (.env) & --restart unless-stopped
            └── Verify /health endpoint (HTTP 200)
   │
   ▼
App EC2 (Docker container :5001) ────► Amazon RDS (PostgreSQL)
```

## Tech Stack
- **Application:** Python 3.11, Flask, Gunicorn, PostgreSQL (Amazon RDS)
- **Containerization:** Docker, Amazon ECR
- **CI/CD & Automation:** Jenkins (Declarative Pipeline), GitHub Webhooks
- **Cloud & OS:** AWS EC2 (Ubuntu Linux, `ap-south-1`), IAM, Security Groups, SSH (Ed25519)

## Key Features
- **Push-based CI/CD:** Every commit pushed to `main` triggers an automated Jenkins build via GitHub webhook.
- **Immutable Image Tagging:** Images are tagged with both the short Git commit SHA and `latest` for traceability and rollback.
- **Secure Secret Handling:** Uses Jenkins Credentials (`aws-account-id`, `schemesathi-ec2-host`, `schemesathi-ec2-ssh`), IAM roles for ECR access, and a server-side `.env` file rather than hardcoding secrets in Git.
- **Automated Health Verification:** Deployment stage validates `http://127.0.0.1:5001/health` after restarting the container.

## Key Troubleshooting & Lessons Learned
- Resolved a persistent `ssh-add: error in libcrypto` failure during the Jenkins deploy stage by regenerating a clean Ed25519 keypair, syncing `authorized_keys` on the target EC2 host, and switching from `sshagent` to `sshUserPrivateKey` for direct key binding.
- Fixed Declarative Pipeline syntax issues (`Expected a stage`) by properly closing `stages {}` before `post {}`.

## Screenshots
| Live Application | Health Check |
| :---: | :---: |
| ![Live App](screenshots/01-live-app.png) | ![Health Check](screenshots/02-health-check.png) |

| Jenkins Pipeline (Green) | GitHub Webhook Delivery |
| :---: | :---: |
| ![Jenkins Pipeline](screenshots/03-jenkins-pipeline-green.png) | ![GitHub Webhook](screenshots/04-github-webhook-200.png) |

| Amazon ECR Images | Running Docker Container |
| :---: | :---: |
| ![ECR Repository](screenshots/05-ecr-repository.png) | ![Docker PS](screenshots/06-docker-ps.png) |

## Local / Environment Setup
Copy `.env.example` to `.env` and populate your PostgreSQL RDS connection string and Flask secret key:
```bash
cp .env.example .env
docker build -t schemesathi:local .
docker run -d --name schemesathi --env-file .env -p 5001:5001 schemesathi:local
```
