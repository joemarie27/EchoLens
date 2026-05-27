"""WebSocket service for real-time gesture streaming."""

import 'package:web_socket_channel/web_socket_channel.dart';
import 'dart:convert';

class WebSocketService {
  WebSocketChannel? _channel;
  final String wsUrl;
  
  WebSocketService(this.wsUrl);

  Future<void> connect(String sessionId, {String? userId}) async {
    try {
      final url = '\$wsUrl/stream?session_id=\$sessionId${userId != null ? '&user_id=\$userId' : ''}';
      _channel = WebSocketChannel.connect(Uri.parse(url));
      print('WebSocket connected: \$url');
    } catch (e) {
      print('WebSocket connection error: \$e');
      rethrow;
    }
  }

  Future<void> chatConnect(String sessionId, {String? userId}) async {
    try {
      final url = '\$wsUrl/chat?session_id=\$sessionId${userId != null ? '&user_id=\$userId' : ''}';
      _channel = WebSocketChannel.connect(Uri.parse(url));
      print('WebSocket chat connected: \$url');
    } catch (e) {
      print('WebSocket chat connection error: \$e');
      rethrow;
    }
  }

  void sendGesture(List<List<double>> landmarks, {String? handSide}) {
    if (_channel == null) return;
    
    final message = jsonEncode({
      'type': 'gesture',
      'landmarks': landmarks,
      'hand_side': handSide,
      'timestamp': DateTime.now().millisecondsSinceEpoch,
    });
    
    _channel!.sink.add(message);
  }

  void sendGestureBatch(List<Map<String, dynamic>> gestures) {
    if (_channel == null) return;
    
    final message = jsonEncode({
      'type': 'gesture_batch',
      'gestures': gestures,
    });
    
    _channel!.sink.add(message);
  }

  Stream<dynamic> get stream => _channel?.stream ?? const Stream.empty();

  void disconnect() {
    _channel?.sink.close();
    _channel = null;
  }
}
