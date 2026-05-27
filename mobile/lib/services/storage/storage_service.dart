"""Local storage service using Hive."""

import 'package:hive/hive.dart';

class StorageService {
  static const String userBoxName = 'user_box';
  static const String translationBoxName = 'translation_box';
  static const String preferencesBoxName = 'preferences_box';

  Future<void> init() async {
    await Hive.openBox(userBoxName);
    await Hive.openBox(translationBoxName);
    await Hive.openBox(preferencesBoxName);
  }

  Future<void> saveAuthToken(String token) async {
    final box = Hive.box(userBoxName);
    await box.put('auth_token', token);
  }

  Future<String?> getAuthToken() async {
    final box = Hive.box(userBoxName);
    return box.get('auth_token');
  }

  Future<void> clearAuthToken() async {
    final box = Hive.box(userBoxName);
    await box.delete('auth_token');
  }

  Future<void> saveUser(Map<String, dynamic> user) async {
    final box = Hive.box(userBoxName);
    await box.put('user', user);
  }

  Future<Map<String, dynamic>?> getUser() async {
    final box = Hive.box(userBoxName);
    return box.get('user');
  }

  Future<void> saveTranslation(Map<String, dynamic> translation) async {
    final box = Hive.box(translationBoxName);
    final id = DateTime.now().millisecondsSinceEpoch;
    await box.put(id, translation);
  }

  Future<List<Map<String, dynamic>>> getTranslations() async {
    final box = Hive.box(translationBoxName);
    return box.values.cast<Map<String, dynamic>>().toList();
  }

  Future<void> savePreferences(Map<String, dynamic> prefs) async {
    final box = Hive.box(preferencesBoxName);
    await box.putAll(prefs);
  }

  Future<Map<String, dynamic>> getPreferences() async {
    final box = Hive.box(preferencesBoxName);
    return Map<String, dynamic>.from(box.toMap());
  }

  Future<void> clearAll() async {
    await Hive.box(userBoxName).clear();
    await Hive.box(translationBoxName).clear();
    await Hive.box(preferencesBoxName).clear();
  }
}
