"""App constants."""

class AppConstants {
  // API Configuration
  static const String baseUrl = 'http://localhost:8000/api/v1';
  static const String webSocketUrl = 'ws://localhost:8000/api/v1/ws';
  
  // Gesture Detection Configuration
  static const double confidenceThreshold = 0.7;
  static const int maxHands = 2;
  static const double predictionSmoothing = 0.8;
  
  // Storage Keys
  static const String userTokenKey = 'user_token';
  static const String refreshTokenKey = 'refresh_token';
  static const String userPreferencesKey = 'user_preferences';
  static const String themeKey = 'theme_mode';
  
  // Camera Configuration
  static const int cameraFrameRate = 30;
  static const int cameraResolutionWidth = 640;
  static const int cameraResolutionHeight = 480;
  
  // WebSocket Configuration
  static const int wsHeartbeatInterval = 30; // seconds
  static const int wsConnectionTimeout = 60; // seconds
  
  // Animation Durations
  static const Duration shortAnimationDuration = Duration(milliseconds: 300);
  static const Duration mediumAnimationDuration = Duration(milliseconds: 500);
  static const Duration longAnimationDuration = Duration(milliseconds: 800);
  
  // UI Configuration
  static const double defaultPadding = 16.0;
  static const double defaultBorderRadius = 12.0;
  static const double defaultElevation = 4.0;
}
