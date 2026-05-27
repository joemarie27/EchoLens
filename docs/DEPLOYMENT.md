"""Deployment guide."""

# SignaVision AI Deployment Guide

Complete guide for deploying SignaVision AI to production.

## Pre-Deployment Checklist

- [ ] Environment variables configured
- [ ] Database migrations tested
- [ ] SSL/TLS certificates obtained
- [ ] Domain name configured
- [ ] Backup strategy in place
- [ ] Monitoring setup
- [ ] Load testing completed
- [ ] Security audit passed

## Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                     Clients (iOS/Android)               │
└────────────────────┬────────────────────────────────────┘
                     │ HTTPS/WSS
┌────────────────────▼────────────────────────────────────┐
│                  Reverse Proxy (Nginx)                  │
│                   SSL Termination                       │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              FastAPI Backend (Gunicorn)                 │
│                 (Multiple workers)                      │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
   ┌────▼──┐   ┌────▼──┐   ┌───▼────┐
   │   DB  │   │ Redis │   │ Models │
   │(PG)   │   │Cache  │   │(S3)    │
   └───────┘   └───────┘   └────────┘
```

## Docker Deployment

### 1. Build Production Image

```bash
# Backend
docker build -t signavision-backend:latest -f docker/Dockerfile.prod ./backend

# Tag for registry
docker tag signavision-backend:latest your-registry/signavision-backend:latest
docker push your-registry/signavision-backend:latest
```

### 2. Production Docker Compose

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  backend:
    image: your-registry/signavision-backend:latest
    environment:
      DATABASE_URL: postgresql://user:pass@postgres:5432/db
      SECRET_KEY: ${SECRET_KEY}
      DEBUG: 'False'
    ports:
      - "8000:8000"
    depends_on:
      - postgres
      - redis
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
    restart: unless-stopped

  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: signavision_db
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - backend
    restart: unless-stopped

volumes:
  postgres_data:
```

### 3. Run Production Stack

```bash
docker-compose -f docker-compose.prod.yml up -d
```

## Kubernetes Deployment

### 1. Create Namespace

```bash
kubectl create namespace signavision
```

### 2. Create Secrets

```bash
kubectl create secret generic signavision-secrets \\
  --from-literal=SECRET_KEY=${SECRET_KEY} \\
  --from-literal=DATABASE_URL=${DATABASE_URL} \\
  -n signavision
```

### 3. Deploy Backend

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: signavision-backend
  namespace: signavision
spec:
  replicas: 3
  selector:
    matchLabels:
      app: signavision-backend
  template:
    metadata:
      labels:
        app: signavision-backend
    spec:
      containers:
      - name: backend
        image: your-registry/signavision-backend:latest
        ports:
        - containerPort: 8000
        env:
        - name: SECRET_KEY
          valueFrom:
            secretKeyRef:
              name: signavision-secrets
              key: SECRET_KEY
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: signavision-secrets
              key: DATABASE_URL
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 10
          periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: signavision-backend
  namespace: signavision
spec:
  selector:
    app: signavision-backend
  ports:
  - port: 80
    targetPort: 8000
  type: LoadBalancer
```

Apply:
```bash
kubectl apply -f deployment.yaml
```

## AWS Deployment

### 1. RDS Database Setup

```bash
aws rds create-db-instance \\
  --db-instance-identifier signavision-db \\
  --db-instance-class db.t3.micro \\
  --engine postgres \\
  --master-username admin \\
  --master-user-password ${DB_PASSWORD}
```

### 2. ECS Task Definition

```json
{
  "family": "signavision-backend",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "your-registry/signavision-backend:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "hostPort": 8000
        }
      ],
      "environment": [
        {
          "name": "DATABASE_URL",
          "value": "${DATABASE_URL}"
        }
      ]
    }
  ]
}
```

### 3. Create ECS Service

```bash
aws ecs create-service \\
  --cluster signavision \\
  --service-name signavision-backend \\
  --task-definition signavision-backend \\
  --desired-count 3 \\
  --launch-type FARGATE
```

## Nginx Configuration

Create `nginx.conf`:

```nginx
upstream backend {
    least_conn;
    server backend:8000 max_fails=3 fail_timeout=30s;
}

server {
    listen 80;
    server_name api.signavision.ai;
    return 301 https://\$server_name\$request_uri;
}

server {
    listen 443 ssl http2;
    server_name api.signavision.ai;

    ssl_certificate /etc/nginx/ssl/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/key.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    client_max_body_size 50M;

    # CORS Headers
    add_header 'Access-Control-Allow-Origin' '*' always;
    add_header 'Access-Control-Allow-Methods' 'GET, POST, PUT, DELETE, OPTIONS' always;
    add_header 'Access-Control-Allow-Headers' 'Content-Type, Authorization' always;

    # Security Headers
    add_header 'X-Content-Type-Options' 'nosniff' always;
    add_header 'X-Frame-Options' 'DENY' always;
    add_header 'X-XSS-Protection' '1; mode=block' always;

    location / {
        proxy_pass http://backend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # WebSocket
    location /api/v1/ws/ {
        proxy_pass http://backend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "Upgrade";
        proxy_set_header Host \$host;
        proxy_read_timeout 86400;
    }
}
```

## Database Migrations

### Run Migrations

```bash
# Docker
docker exec signavision_backend python -m alembic upgrade head

# Local
alembic upgrade head
```

### Create Migration

```bash
alembic revision --autogenerate -m "Add new column"
```

## Monitoring & Logging

### Setup Logging

Add to `docker-compose.yml`:

```yaml
logging:
  driver: json-file
  options:
    max-size: "10m"
    max-file: "3"
```

### Monitor with Prometheus

```yaml
services:
  prometheus:
    image: prom/prometheus
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
    ports:
      - "9090:9090"
```

### Setup ELK Stack

```bash
docker-compose -f docker-compose.elk.yml up -d
```

## SSL/TLS Certificates

### Using Let's Encrypt

```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx

# Obtain certificate
sudo certbot certonly --standalone -d api.signavision.ai

# Auto-renewal
sudo systemctl enable certbot.timer
```

## Backup Strategy

### Database Backup

```bash
# Manual backup
pg_dump signavision_db > backup.sql

# Automated backup (cron)
0 2 * * * pg_dump signavision_db > /backups/db-\$(date +\\%Y\\%m\\%d).sql
```

### AWS S3 Backup

```bash
# Upload backup
aws s3 cp backup.sql s3://signavision-backups/db-backup.sql

# Setup lifecycle policy
aws s3api put-bucket-lifecycle-configuration \\
  --bucket signavision-backups \\
  --lifecycle-configuration file://lifecycle.json
```

## Performance Optimization

### Database Optimization

```sql
-- Add indexes
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_translations_user_id ON translations(user_id);
CREATE INDEX idx_translations_created_at ON translations(created_at);

-- Analyze
ANALYZE;
```

### Caching with Redis

Configure in backend:
```python
CACHE_REDIS_URL = "redis://redis:6379"
```

### CDN Configuration

```bash
# Configure CloudFront for media distribution
aws cloudfront create-distribution --distribution-config file://cloudfront.json
```

## Scaling

### Horizontal Scaling

```bash
# Scale backend service
docker-compose scale backend=3
```

### Load Balancing

Use Nginx upstream or AWS ELB:

```nginx
upstream backend {
    least_conn;
    server backend1:8000;
    server backend2:8000;
    server backend3:8000;
}
```

## Health Checks

### Endpoint Monitoring

```bash
curl -f http://localhost:8000/health || exit 1
```

### Synthetic Monitoring

```python
# Monitor key workflows
import requests

response = requests.post(
    'http://api.signavision.ai/api/v1/auth/login',
    json={'email': 'test@example.com', 'password': 'test123'}
)
assert response.status_code == 200
```

## Rollback Procedure

```bash
# Docker
docker-compose down
docker pull your-registry/signavision-backend:previous
docker-compose up -d

# Kubernetes
kubectl rollout undo deployment/signavision-backend
```

## Post-Deployment Verification

- [ ] API responding to requests
- [ ] Database migrations completed
- [ ] WebSocket connections working
- [ ] Authentication functioning
- [ ] Health checks passing
- [ ] Logs being generated
- [ ] Monitoring active
- [ ] Backups running

## Support

For deployment issues, contact: devops@signavision.ai

---

**Last Updated**: 2024-01-15
