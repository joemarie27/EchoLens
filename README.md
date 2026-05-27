"""Comprehensive README documentation."""

# SignaVision AI - Hand Sign Language Translator

An AI-powered mobile application that translates hand sign language to text and speech in real-time using computer vision and machine learning.

## 🎯 Features

### Core Features
- **Real-time Hand Detection**: Uses MediaPipe to detect and track hand landmarks
- **Gesture Recognition**: AI-powered gesture classification using TensorFlow
- **Instant Translation**: Converts hand signs to text in real-time
- **Text-to-Speech**: Optional voice output for translated text
- **Offline Support**: TensorFlow Lite models for offline gesture recognition
- **Conversation Mode**: Live subtitle and two-way communication interface

### User Features
- **Authentication**: Secure JWT-based auth with Google OAuth support
- **Translation History**: Save and search previous translations
- **Dark/Light Mode**: Modern theming support
- **Multi-language**: Support for multiple languages
- **Customizable Settings**: Adjust AI sensitivity, voice speed, and more
- **Accessibility**: WCAG-compliant accessibility features

## 🏗️ Architecture

### Project Structure

```
EchoLens/
├── mobile/              # Flutter frontend
│   ├── lib/
│   │   ├── core/       # Core utilities, config, exceptions
│   │   ├── features/   # Feature modules (auth, camera, history, etc.)
│   │   ├── services/   # API, WebSocket, Storage services
│   │   ├── shared/     # Shared widgets and extensions
│   │   ├── theme/      # Theme configuration
│   │   └── routes/     # Navigation configuration
│   └── pubspec.yaml
│
├── backend/             # Python FastAPI backend
│   ├── app/
│   │   ├── api/        # API endpoints
│   │   ├── core/       # Configuration, security
│   │   ├── models/     # Database models and schemas
│   │   ├── services/   # Business logic
│   │   ├── websocket/  # WebSocket management
│   │   ├── database/   # Database configuration
│   │   └── ai/         # AI/ML inference
│   ├── migrations/     # Alembic database migrations
│   ├── main.py         # FastAPI application
│   └── requirements.txt
│
├── ai/                  # AI/ML training pipeline
│   ├── datasets/       # Training data
│   ├── training/       # Training scripts
│   ├── models/         # Model files and checkpoints
│   ├── inference/      # Inference utilities
│   └── scripts/        # Data processing scripts
│
├── docker/             # Docker configuration
│   ├── docker-compose.yml
│   ├── Dockerfile
│   └── Dockerfile.prod
│
└── docs/               # Documentation
```

## 🚀 Getting Started

### Prerequisites

- Flutter 3.0+
- Python 3.11+
- PostgreSQL 15+
- Docker & Docker Compose (for containerized setup)
- Node.js (for some utilities)

### Backend Setup

1. **Clone the repository**
```bash
cd EchoLens
cd backend
```

2. **Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Initialize database**
```bash
python -m alembic upgrade head
```

6. **Run the server**
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to mobile directory**
```bash
cd mobile
```

2. **Get Flutter dependencies**
```bash
flutter pub get
```

3. **Run the app**
```bash
flutter run
```

### Using Docker

1. **Start all services**
```bash
cd docker
docker-compose up -d
```

2. **Create database migrations**
```bash
docker exec signavision_backend python -m alembic upgrade head
```

3. **Access services**
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - PostgreSQL: localhost:5432

## 📱 Mobile App

### Tech Stack
- **Framework**: Flutter
- **State Management**: Riverpod
- **Navigation**: GoRouter
- **API Client**: Dio
- **WebSocket**: web_socket_channel
- **UI**: Material 3 with custom themes
- **TensorFlow Lite**: On-device AI inference
- **MediaPipe**: Hand detection and landmark extraction

### Key Files
- `lib/main.dart` - App entry point
- `lib/theme/app_theme.dart` - Theme configuration
- `lib/routes/app_router.dart` - Navigation routes
- `lib/services/` - External services
- `lib/features/` - Feature modules

### Building for Production

iOS:
```bash
flutter build ios --release
```

Android:
```bash
flutter build apk --release
# or
flutter build appbundle --release
```

## 🔧 Backend

### Tech Stack
- **Framework**: FastAPI
- **Database**: PostgreSQL + SQLAlchemy
- **Authentication**: JWT + OAuth
- **AI/ML**: TensorFlow, MediaPipe, OpenCV
- **Real-time**: WebSockets
- **API Documentation**: Swagger/OpenAPI

### API Endpoints

#### Authentication
- `POST /api/v1/auth/register` - Register user
- `POST /api/v1/auth/login` - Login user
- `POST /api/v1/auth/refresh` - Refresh token
- `GET /api/v1/auth/me` - Get current user
- `PUT /api/v1/auth/preferences` - Update preferences
- `POST /api/v1/auth/change-password` - Change password

#### Gesture Recognition
- `POST /api/v1/gestures/detect` - Detect gesture
- `GET /api/v1/gestures/history` - Get translation history
- `GET /api/v1/gestures/history/{id}` - Get translation details
- `DELETE /api/v1/gestures/history/{id}` - Delete translation
- `POST /api/v1/gestures/tts` - Generate speech

#### WebSocket
- `WS /api/v1/ws/stream` - Real-time gesture stream
- `WS /api/v1/ws/chat` - Chat mode with gestures
- `GET /api/v1/ws/status` - WebSocket server status

### Database Schema

#### Users Table
- Stores user account information
- Supports JWT and OAuth authentication
- User preferences (theme, language, TTS settings)

#### Translations Table
- Stores translation history
- Includes landmarks, confidence scores
- Timestamps for analytics

#### Gestures Table
- Reference table for gesture definitions
- Categories (letters, words, phrases)
- Training data statistics

## 🤖 AI/ML

### Model Architecture

**Input**: 21 hand landmarks (x, y, z coordinates)
**Output**: Gesture classification (26 letters + common words)

### Training Pipeline

1. **Data Collection**: Gather hand gesture samples
2. **Preprocessing**: Normalize landmarks, augment data
3. **Model Training**: Train neural network classifier
4. **Evaluation**: Test accuracy and performance
5. **Conversion**: Export to TensorFlow Lite
6. **Deployment**: Use lite model for mobile inference

### Running Training

```bash
cd ai
python scripts/train_model.py
```

### Hand Landmarks (MediaPipe)

The model uses 21 hand landmarks:
- Wrist (1 point)
- Palm (4 points)
- Fingers (4 points per finger × 5 = 20 points)

Each landmark has x, y, z coordinates normalized to [-1, 1] range.

## 🔐 Security

### JWT Authentication
- 30-minute access token expiration
- 7-day refresh token expiration
- HS256 signing algorithm

### Password Security
- Bcrypt hashing with salting
- Minimum 8 character requirement
- HTTPS/TLS in production

### API Security
- CORS configuration
- Rate limiting
- Request validation with Pydantic
- SQL injection prevention (SQLAlchemy ORM)

### Database Security
- PostgreSQL with encrypted passwords
- Connection pooling with SSL option
- Regular backups recommended

## 📊 Database Schema

See `docs/DATABASE_SCHEMA.md` for detailed schema documentation.

## 🔧 Configuration

### Backend Configuration (`.env`)

```env
# API
DEBUG=False
HOST=0.0.0.0
PORT=8000

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/signavision_db

# JWT
SECRET_KEY=your-super-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=30

# AI/ML
MODEL_PATH=./models/gesture_classifier.h5
TFLITE_MODEL_PATH=./models/gesture_classifier.tflite
CONFIDENCE_THRESHOLD=0.7
```

## 📈 Performance Optimization

### Mobile App
- Frame rate: 30 FPS
- WebSocket for real-time updates
- Local TensorFlow Lite models
- Efficient image processing

### Backend
- Connection pooling for database
- Async/await for I/O operations
- WebSocket for streaming responses
- Redis caching (optional)

## 🧪 Testing

### Backend Tests
```bash
pytest tests/
```

### Frontend Tests
```bash
flutter test
```

## 📦 Deployment

### Production Deployment

1. **Build Docker images**
```bash
docker build -t signavision-backend:prod -f docker/Dockerfile.prod ./backend
```

2. **Deploy with Docker Compose**
```bash
docker-compose -f docker/docker-compose.yml up -d
```

3. **Configure reverse proxy** (Nginx)
See `docs/DEPLOYMENT.md`

## 🐛 Troubleshooting

### Backend Issues

**Port 8000 already in use**
```bash
lsof -i :8000
kill -9 <PID>
```

**Database connection failed**
- Check PostgreSQL is running
- Verify DATABASE_URL in .env
- Check database credentials

**TensorFlow not importing**
```bash
pip install --upgrade tensorflow
```

### Mobile Issues

**Camera permission denied**
- Grant camera permission in settings
- Check `pubspec.yaml` for camera package

**WebSocket connection failed**
- Verify backend is running
- Check WebSocket URL in config
- Check firewall settings

## 📚 API Documentation

Interactive API docs available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see `LICENSE` file for details.

## 👥 Team

SignaVision AI Team

## 🙏 Acknowledgments

- MediaPipe by Google
- TensorFlow team
- Flutter community
- FastAPI creators

## 📧 Support

For issues and questions, please create an issue on GitHub or contact support@signavision.ai

---

**Last Updated**: 2024
**Version**: 1.0.0
