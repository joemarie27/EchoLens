"""Root-level README for project context."""

# EchoLens - SignaVision AI

A comprehensive production-ready AI-powered Hand Sign Language Translator mobile application built with Flutter and Python FastAPI.

## 📂 Project Structure

```
EchoLens/
├── mobile/          # Flutter frontend application
├── backend/         # Python FastAPI backend service
├── ai/              # AI/ML training and inference
├── docker/          # Docker configuration
├── docs/            # Project documentation
└── README.md        # This file
```

## 🎯 Project Components

### Mobile (`./mobile`)
- **Framework**: Flutter with Dart
- **State Management**: Riverpod
- **Navigation**: GoRouter
- **Features**: Camera, gesture detection, translation history, settings
- **Status**: ✅ Complete base structure ready for feature implementation

### Backend (`./backend`)
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL
- **Authentication**: JWT + OAuth
- **Real-time**: WebSockets
- **AI/ML**: TensorFlow, MediaPipe, OpenCV
- **Status**: ✅ Complete API endpoints and services

### AI/ML (`./ai`)
- **Hand Detection**: MediaPipe
- **Gesture Classification**: TensorFlow
- **Model Export**: TensorFlow Lite for mobile
- **Training Pipeline**: Scripts for model training
- **Status**: ✅ Training infrastructure ready

### Infrastructure (`./docker`)
- **Backend**: Dockerfile with Gunicorn
- **Docker Compose**: Full stack setup
- **Nginx**: Reverse proxy configuration
- **Production**: Optimized Dockerfile for production

### Documentation (`./docs`)
- API Documentation
- Deployment Guide
- Getting Started Guide
- Architecture Overview

## 🚀 Quick Start

### Using Docker (Recommended)

```bash
cd docker
docker-compose up -d
```

Then navigate to:
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Manual Setup

**Backend:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

**Frontend:**
```bash
cd mobile
flutter pub get
flutter run
```

## 📚 Documentation

- [Main README](./README.md) - Complete project documentation
- [Getting Started](./docs/GETTING_STARTED.md) - Setup instructions
- [API Documentation](./docs/API_DOCUMENTATION.md) - API reference
- [Deployment Guide](./docs/DEPLOYMENT.md) - Production deployment

## ✨ Key Features

- ✅ Real-time hand gesture detection
- ✅ AI-powered gesture recognition
- ✅ Translation to text
- ✅ Text-to-speech conversion
- ✅ Translation history
- ✅ Dark/Light mode
- ✅ Offline support
- ✅ WebSocket real-time updates
- ✅ JWT authentication
- ✅ Responsive design

## 🛠️ Technology Stack

**Frontend:**
- Flutter 3.0+
- Riverpod (state management)
- GoRouter (navigation)
- Dio (HTTP client)
- TensorFlow Lite (on-device AI)

**Backend:**
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- TensorFlow
- MediaPipe
- WebSockets

**Infrastructure:**
- Docker & Docker Compose
- Nginx
- PostgreSQL
- Redis (optional)

## 📊 Architecture

```
Clients (iOS/Android)
       ↓
   HTTPS/WSS
       ↓
Nginx (Reverse Proxy)
       ↓
FastAPI Backend (Multiple workers)
       ↓
PostgreSQL + Redis + S3
```

## 🔐 Security

- JWT authentication with refresh tokens
- Bcrypt password hashing
- CORS configuration
- SQL injection prevention
- Rate limiting
- SSL/TLS support

## 📈 Performance

- 30 FPS camera processing
- WebSocket for real-time updates
- Connection pooling
- Redis caching support
- TensorFlow Lite for mobile inference

## 🧪 Testing

```bash
# Backend tests
pytest tests/

# Frontend tests
flutter test
```

## 📦 Deployment

Fully containerized with Docker Compose. See [DEPLOYMENT.md](./docs/DEPLOYMENT.md) for:
- AWS deployment
- Kubernetes setup
- Nginx configuration
- SSL/TLS setup
- Database backups

## 🤝 Contributing

1. Fork repository
2. Create feature branch
3. Make changes
4. Submit pull request

## 📝 File Structure

```
EchoLens/
├── mobile/
│   ├── lib/
│   │   ├── main.dart
│   │   ├── core/              # Configuration, exceptions, constants
│   │   ├── features/          # Feature modules
│   │   ├── services/          # API, WebSocket, Storage services
│   │   ├── shared/            # Shared widgets and utilities
│   │   ├── theme/             # Theme configuration
│   │   └── routes/            # Navigation
│   ├── pubspec.yaml
│   └── test/
│
├── backend/
│   ├── app/
│   │   ├── api/               # API endpoints
│   │   ├── core/              # Config, security
│   │   ├── models/            # DB models and schemas
│   │   ├── services/          # Business logic
│   │   ├── websocket/         # WebSocket management
│   │   ├── database/          # DB configuration
│   │   └── ai/                # AI inference
│   ├── migrations/            # Database migrations
│   ├── main.py               # FastAPI app entry
│   ├── requirements.txt
│   └── tests/
│
├── ai/
│   ├── datasets/             # Training data
│   ├── training/             # Training scripts
│   ├── models/               # Trained models
│   ├── inference/            # Inference utilities
│   └── scripts/              # Data processing
│
├── docker/
│   ├── docker-compose.yml
│   ├── Dockerfile
│   └── Dockerfile.prod
│
├── docs/
│   ├── README.md
│   ├── API_DOCUMENTATION.md
│   ├── DEPLOYMENT.md
│   └── GETTING_STARTED.md
│
└── README.md (this file)
```

## 📞 Support

- Email: support@signavision.ai
- Issues: [GitHub Issues](https://github.com/yourusername/signavision-ai/issues)

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- MediaPipe by Google
- TensorFlow team
- Flutter community
- FastAPI creators

---

**Project Status**: ✅ Production-Ready

**Last Updated**: January 2024

**Version**: 1.0.0
