import 'package:flutter_test/flutter_test.dart';
import 'package:mavie/models/coloring_progress.dart';

void main() {
  group('ColoringProgress Tests', () {
    test('Initial empty progress calculations', () {
      final progress = ColoringProgress.empty('test_art', 100);
      expect(progress.artworkId, equals('test_art'));
      expect(progress.completedIndices.length, equals(0));
      expect(progress.totalFillablePixels, equals(100));
      expect(progress.progressFraction, equals(0.0));
      expect(progress.progressPercent, equals(0));
      expect(progress.isCompleted, isFalse);
    });

    test('Progress updates when pixels are marked', () {
      final progress = ColoringProgress.empty('test_art', 4);

      expect(progress.markCompleted(0), isTrue);
      expect(progress.progressFraction, equals(0.25));
      expect(progress.progressPercent, equals(25));
      expect(progress.isCompleted, isFalse);

      // Duplicate mark returns false and does not change progress
      expect(progress.markCompleted(0), isFalse);
      expect(progress.progressPercent, equals(25));

      progress.markCompleted(1);
      progress.markCompleted(2);
      expect(progress.progressPercent, equals(75));
      expect(progress.isCompleted, isFalse);

      // Final pixel reaches 100% completion
      progress.markCompleted(3);
      expect(progress.progressFraction, equals(1.0));
      expect(progress.progressPercent, equals(100));
      expect(progress.isCompleted, isTrue);
    });

    test('JSON serialization and restoration', () {
      final progress = ColoringProgress.empty('cat_0001', 200);
      progress.markCompleted(5);
      progress.markCompleted(12);
      progress.markCompleted(99);

      final jsonMap = progress.toJson();
      final restored = ColoringProgress.fromJson(jsonMap);

      expect(restored.artworkId, equals('cat_0001'));
      expect(restored.totalFillablePixels, equals(200));
      expect(restored.completedIndices.length, equals(3));
      expect(restored.isCompletedIndex(5), isTrue);
      expect(restored.isCompletedIndex(12), isTrue);
      expect(restored.isCompletedIndex(99), isTrue);
      expect(restored.isCompletedIndex(1), isFalse);
    });
  });
}
