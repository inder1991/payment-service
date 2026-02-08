# payment-service

Payment processing service

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally  
python src/main.py

# Server starts on http://localhost:8003
```

## 🐳 Docker

```bash
# Build image
docker build -t payment-service:v1 .

# Run container
docker run -p 8003:8003 payment-service:v1
```

## ☸️ Kubernetes Deployment

```bash
# Deploy with Helm
helm install payment-service ./helm \
  --namespace ecommerce \
  --create-namespace

# Port forward to test
kubectl port-forward svc/payment-service 8003:8003 -n ecommerce
```

## 📁 Project Structure

```
payment-service/
├── src/
│   ├── main.py          # Application entry point
│   ├── models/          # Data models
│   ├── routes/          # API routes
│   └── utils/           # Utilities
├── tests/               # Test files
├── helm/                # Helm chart
├── Dockerfile           # Container definition
└── requirements.txt     # Python dependencies
```

## 🔧 Configuration

Environment variables:
- `DATABASE_URL` - Database connection string (if applicable)
- `PORT` - Service port (default: 8003)
- Other service-specific configs

## 🛠️ Tech Stack

- Python 3.11
- FastAPI
- SQLAlchemy (if database)
- PostgreSQL (if database)
- Pydantic

## 📊 API Documentation

Once running, visit: http://localhost:8003/docs
# payment-service
