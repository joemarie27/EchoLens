"""Custom exceptions for the app."""

class AppException implements Exception {
  final String message;
  final String? code;

  AppException({required this.message, this.code});

  @override
  String toString() => message;
}

class NetworkException extends AppException {
  NetworkException({required String message}) : super(message: message);
}

class AuthException extends AppException {
  AuthException({required String message}) : super(message: message);
}

class ValidationException extends AppException {
  ValidationException({required String message}) : super(message: message);
}

class CameraException extends AppException {
  CameraException({required String message}) : super(message: message);
}
