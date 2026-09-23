/// Tracks coloring progress for an artwork.
/// Progress formula: completedFillablePixels / totalFillablePixels
/// Background pixels (0) are excluded.
class ColoringProgress {
  final String artworkId;
  final Set<int> completedIndices;
  final int totalFillablePixels;
  final DateTime lastUpdated;

  ColoringProgress({
    required this.artworkId,
    Set<int>? completedIndices,
    required this.totalFillablePixels,
    DateTime? lastUpdated,
  })  : completedIndices = completedIndices ?? <int>{},
        lastUpdated = lastUpdated ?? DateTime.now();

  /// Empty progress for a new artwork
  factory ColoringProgress.empty(String artworkId, int totalFillable) {
    return ColoringProgress(
      artworkId: artworkId,
      completedIndices: <int>{},
      totalFillablePixels: totalFillable,
    );
  }

  /// Whether all fillable pixels have been colored
  bool get isCompleted =>
      totalFillablePixels > 0 && completedIndices.length >= totalFillablePixels;

  /// Progress fraction between 0.0 and 1.0
  double get progressFraction {
    if (totalFillablePixels == 0) return 0.0;
    return (completedIndices.length / totalFillablePixels).clamp(0.0, 1.0);
  }

  /// Progress percentage (0 - 100)
  int get progressPercent => (progressFraction * 100).round();

  /// Check if a specific pixel index has been colored
  bool isCompletedIndex(int index) => completedIndices.contains(index);

  /// Mark pixel index as completed. Returns true if it was newly added.
  bool markCompleted(int index) {
    return completedIndices.add(index);
  }

  /// Serialize to JSON map for local storage
  Map<String, dynamic> toJson() => {
        'artworkId': artworkId,
        'completed': isCompleted,
        'total': totalFillablePixels,
        'indices': completedIndices.toList(),
        'lastUpdated': lastUpdated.toIso8601String(),
      };

  /// Deserialize from local storage JSON
  factory ColoringProgress.fromJson(Map<String, dynamic> json) {
    final artworkId = json['artworkId'] as String;
    final total = json['total'] as int? ?? 0;
    final rawIndices = json['indices'] as List<dynamic>? ?? [];
    final indices = rawIndices.map((e) => (e as num).toInt()).toSet();
    final dtStr = json['lastUpdated'] as String?;
    final dt = dtStr != null ? DateTime.tryParse(dtStr) ?? DateTime.now() : DateTime.now();

    return ColoringProgress(
      artworkId: artworkId,
      completedIndices: indices,
      totalFillablePixels: total,
      lastUpdated: dt,
    );
  }
}
