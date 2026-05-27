"""Providers for app-wide state management."""

import 'package:flutter_riverpod/flutter_riverpod.dart';

final themeModeProvider = StateProvider<bool>((ref) => true); // true = dark

final authTokenProvider = StateProvider<String?>((ref) => null);

final userIdProvider = StateProvider<String?>((ref) => null);

final isLoadingProvider = StateProvider<bool>((ref) => false);

final errorMessageProvider = StateProvider<String?>((ref) => null);
