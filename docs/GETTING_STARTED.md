"""Getting started guide."""

# Getting Started with SignaVision AI

Step-by-step guide to set up and run SignaVision AI locally.

## Prerequisites

Make sure you have installed:

- **Flutter**: [Install Flutter](https://flutter.dev/docs/get-started/install) (v3.0+)
- **Python**: [Install Python](https://www.python.org/downloads/) (v3.11+)
- **PostgreSQL**: [Install PostgreSQL](https://www.postgresql.org/download/) (v15+)
- **Git**: [Install Git](https://git-scm.com/downloads)
- **Docker** (optional): [Install Docker](https://www.docker.com/products/docker-desktop)

## Quick Start with Docker

The easiest way to get started is using Docker Compose:

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/signavision-ai.git
cd signavision-ai
```

### 2. Start Services

```bash
cd docker
docker-compose up -d
```

This starts:
- PostgreSQL database on localhost:5432
- FastAPI backend on localhost:8000
- Redis cache on localhost:6379

### 3. Initialize Database

```bash
docker exec signavision_backend python -m alembic upgrade head
```

### 4. Verify Backend

Open http://localhost:8000/docs to see API documentation.

### 5. Run Mobile App

```bash
cd ../mobile
flutter pub get
flutter run
```

## Manual Setup

### Backend Setup

#### 1. Create Virtual Environment

```bash
cd backend
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

#### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 3. Setup Database

Create PostgreSQL database:

```sql
CREATE USER signavision_user WITH PASSWORD 'signavision_password';
CREATE DATABASE signavision_db OWNER signavision_user;
```

#### 4. Configure Environment

```bash
cp .env.example .env
```

Edit `.env`:

```env
DEBUG=False
DATABASE_URL=postgresql://signavision_user:signavision_password@localhost:5432/signavision_db
SECRET_KEY=your-super-secret-key-change-this
```

#### 5. Run Migrations

```bash
python -m alembic upgrade head
```

#### 6. Start Backend

```bash
python main.py
```

Backend will be available at: **http://localhost:8000**

API documentation: **http://localhost:8000/docs**

### Frontend Setup

#### 1. Navigate to Mobile Directory

```bash
cd mobile
```

#### 2. Get Dependencies

```bash
flutter pub get
```

#### 3. Run Development Build

```bash
# iOS
flutter run -d macos

# Android
flutter run -d android

# Web
flutter run -d web
```

#### 4. Configure API URL

Edit `lib/core/constants/app_constants.dart`:

```dart
static const String baseUrl = 'http://localhost:8000/api/v1';
static const String webSocketUrl = 'ws://localhost:8000/api/v1/ws';
```

## Verify Installation

### Backend Verification

```bash
# Health check
curl http://localhost:8000/health

# Should return:
# {"status":"healthy","service":"SignaVision AI Backend"}

# API documentation
curl http://localhost:8000/

# Should return app info
```

### Database Verification

```bash
# Connect to database
psql -U signavision_user -d signavision_db

# List tables
\\dt

# Should show: users, translations, gestures tables
```

### Frontend Verification

- App should start without errors
- Home screen should display
- Navigation should work

## Troubleshooting

### Python Virtual Environment Issues

```bash
# Remove and recreate venv
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Database Connection Issues

```bash
# Check PostgreSQL running
brew services list  # macOS
sudo systemctl status postgresql  # Linux

# Verify connection
psql -U signavision_user -d signavision_db -c "SELECT 1"
```

### Port Already in Use

```bash
# Find process using port
lsof -i :8000

# Kill process
kill -9 <PID>
```

### Flutter Build Issues

```bash
# Clean project
flutter clean
flutter pub get

# Update Flutter
flutter upgrade

# Check environment
flutter doctor
```

## Development Workflow

### 1. Backend Development

Start backend in development mode:

```bash
cd backend
source venv/bin/activate
python main.py
```

Changes are auto-reloaded due to `RELOAD=True`.

### 2. Frontend Development

Start mobile app:

```bash
cd mobile
flutter run
```

Hot reload with `r` during development.

### 3. Testing

Backend:
```bash
pytest tests/
```

Frontend:
```bash
flutter test
```

## API Usage Example

### Login

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \\
  -H "Content-Type: application/json" \\
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

### Detect Gesture

```bash
curl -X POST http://localhost:8000/api/v1/gestures/detect \\
  -H "Authorization: Bearer <token>" \\
  -H "Content-Type: application/json" \\
  -d '{
    "landmarks": [
      [0.5, 0.5, 0.0],
      [0.51, 0.49, 0.0]
    ]
  }'
```

## Next Steps

1. Read [Backend API Documentation](./API_DOCUMENTATION.md)
2. Explore [Architecture Guide](./ARCHITECTURE.md)
3. Review [Database Schema](./DATABASE_SCHEMA.md)
4. Check [Deployment Guide](./DEPLOYMENT.md)

## Common Commands

### Database

```bash
# Connect to database
psql -U signavision_user -d signavision_db

# Backup database
pg_dump signavision_db > backup.sql

# Restore database
psql signavision_db < backup.sql
```

### Backend

```bash
# Format code
black app/

# Run linter
pylint app/

# Run tests
pytest tests/

# Generate requirements
pip freeze > requirements.txt
```

### Frontend

```bash
# Format code
dart format lib/

# Analyze code
dart analyze

# Build APK
flutter build apk --release

# Build iOS
flutter build ios --release
```

## Docker Commands

```bash
# View logs
docker-compose logs -f backend

# Stop services
docker-compose down

# Remove volumes
docker-compose down -v

# Rebuild images
docker-compose up -d --build
```

## Useful Links

- [Flutter Documentation](https://flutter.dev/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Riverpod Documentation](https://riverpod.dev)
- [MediaPipe Documentation](https://mediapipe.dev)

## Getting Help

- Check existing [issues](https://github.com/yourusername/signavision-ai/issues)
- Create new [issue](https://github.com/yourusername/signavision-ai/issues/new)
- Email: support@signavision.ai

---

**Happy coding! 🚀**

For more information, see the main [README.md](../README.md)
