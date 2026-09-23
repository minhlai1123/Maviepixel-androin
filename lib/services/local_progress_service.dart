import 'dart:convert';
import 'package:shared_preferences/shared_preferences.dart';
import '../models/coloring_progress.dart';

/// Manages persistence of coloring progress using SharedPreferences.
/// Only saves dynamic user state (completed pixel indices, completion status),
/// keeping storage size minimal and fast.
class LocalProgressService {
  static const String _keyPrefix = 'mavie_progress_';
  static const String _summaryKey = 'mavie_progress_summaries';

  final SharedPreferences? _prefs;

  LocalProgressService([this._prefs]);

  Future<SharedPreferences> get _instance async =>
      _prefs ?? await SharedPreferences.getInstance();

  /// Load coloring progress for a specific artwork
  Future<ColoringProgress> loadProgress(String artworkId, int totalFillable) async {
    final prefs = await _instance;
    final jsonStr = prefs.getString('$_keyPrefix$artworkId');
    if (jsonStr == null || jsonStr.isEmpty) {
      return ColoringProgress.empty(artworkId, totalFillable);
    }

    try {
      final map = json.decode(jsonStr) as Map<String, dynamic>;
      final progress = ColoringProgress.fromJson(map);
      // Ensure totalFillable is updated from current artwork
      return ColoringProgress(
        artworkId: artworkId,
        completedIndices: progress.completedIndices,
        totalFillablePixels: totalFillable > 0 ? totalFillable : progress.totalFillablePixels,
        lastUpdated: progress.lastUpdated,
      );
    } catch (_) {
      return ColoringProgress.empty(artworkId, totalFillable);
    }
  }

  /// Save progress for an artwork and update the quick summary index
  Future<void> saveProgress(ColoringProgress progress) async {
    final prefs = await _instance;
    final jsonStr = json.encode(progress.toJson());
    await prefs.setString('$_keyPrefix${progress.artworkId}', jsonStr);

    // Update gallery quick summary (fraction between 0.0 and 1.0)
    final summaryStr = prefs.getString(_summaryKey);
    Map<String, dynamic> summary = {};
    if (summaryStr != null && summaryStr.isNotEmpty) {
      try {
        summary = json.decode(summaryStr) as Map<String, dynamic>;
      } catch (_) {}
    }
    summary[progress.artworkId] = progress.progressFraction;
    await prefs.setString(_summaryKey, json.encode(summary));
  }

  /// Get quick progress summary for all artworks to display in Gallery cards
  /// Returns map of artworkId -> progressFraction (0.0 to 1.0)
  Future<Map<String, double>> getAllProgressSummaries() async {
    final prefs = await _instance;
    final summaryStr = prefs.getString(_summaryKey);
    if (summaryStr == null || summaryStr.isEmpty) return {};

    try {
      final Map<String, dynamic> raw = json.decode(summaryStr) as Map<String, dynamic>;
      return raw.map((k, v) => MapEntry(k, (v as num).toDouble()));
    } catch (_) {
      return {};
    }
  }

  /// Reset/clear progress for an artwork
  Future<void> clearProgress(String artworkId) async {
    final prefs = await _instance;
    await prefs.remove('$_keyPrefix$artworkId');

    final summaryStr = prefs.getString(_summaryKey);
    if (summaryStr != null) {
      try {
        final summary = json.decode(summaryStr) as Map<String, dynamic>;
        summary.remove(artworkId);
        await prefs.setString(_summaryKey, json.encode(summary));
      } catch (_) {}
    }
  }
}
