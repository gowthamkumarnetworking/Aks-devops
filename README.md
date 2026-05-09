# Aks-devops
cd ~/hello-world-aks

cat > README.md << 'EOF'
# Python Flask App — Deployed to AKS via Azure DevOps CI/CD

![Azure DevOps](https://img.shields.io/badge/Azure%20DevOps-CI%2FCD-0078D4?logo=azuredevops)
![AKS](https://img.shields.io/badge/AKS-Kubernetes-326CE5?logo=kubernetes)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python)
![Docker](https://img.shields.io/badge/Docker-Container-2496ED?logo=docker)

## Architecture
git push → Azure DevOps Pipeline → Docker Build → ACR → AKS Rolling Update → Live App

## Tech Stack
- Python 3.11 + Flask 3.0 + Gunicorn
- Azure Container Registry (ACR)
- Azure Kubernetes Service (AKS)
- Azure DevOps CI/CD Pipeline

## API Endpoints
| Endpoint | Description |
|----------|-------------|
| `/`      | UI dashboard |
| `/api`   | JSON response |
| `/health`| Health check |
| `/info`  | System info |

## Quick Start
```bash
# Clone
git clone https://github.com/gowthamkumarnetworking/Aks-devops.git

# Run locally
pip install -r requirements.txt
python app/main.py
```

## Live Demo
Deployed at: http://20.242.133.4
EOF

git add README.md
git commit -m "add README"
git push origin main
git push github main
