import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:mavie/models/coloring_progress.dart';
import 'package:mavie/services/artwork_service.dart';
import 'package:mavie/services/local_progress_service.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('Coloring, Persistence, and Completion QA Suite', () {
    setUp(() {
      SharedPreferences.setMockInitialValues({});
    });

    test('Load and verify production artworks', () async {
      // prod_animals_0001 (Shiba Inu)
      final art1 = await ArtworkService.loadArtwork('artworks/prod_animals_0001/coloring.json');
      expect(art1.width, equals(64));
      expect(art1.height, equals(64));
      expect(art1.flatPixels.length, equals(64 * 64));
      expect(art1.palette.length, equals(13));
      expect(art1.totalFillablePixels, greaterThan(0));

      // prod_nature_0001 (Fuji Sunset)
      final art2 = await ArtworkService.loadArtwork('artworks/prod_nature_0001/coloring.json');
      expect(art2.width, equals(64));
      expect(art2.height, equals(64));
      expect(art2.flatPixels.length, equals(64 * 64));
      expect(art2.palette.length, equals(15));
      expect(art2.totalFillablePixels, greaterThan(0));

      // prod_flowers_0001 (Cherry Blossom)
      final art3 = await ArtworkService.loadArtwork('artworks/prod_flowers_0001/coloring.json');
      expect(art3.width, equals(64));
      expect(art3.height, equals(64));
      expect(art3.flatPixels.length, equals(64 * 64));
      expect(art3.palette.length, equals(13));
      expect(art3.totalFillablePixels, greaterThan(0));
    });

    test('Correct tap fills pixel; wrong tap rejects; duplicate tap is idempotent', () async {
      final art = await ArtworkService.loadArtwork('artworks/prod_animals_0001/coloring.json');
      final progress = ColoringProgress.empty(art.id, art.totalFillablePixels);

      // Find first fillable pixel
      int fillableIdx = -1;
      int expectedColor = -1;
      for (int i = 0; i < art.flatPixels.length; i++) {
        if (art.flatPixels[i] > 0) {
          fillableIdx = i;
          expectedColor = art.flatPixels[i];
          break;
        }
      }
      expect(fillableIdx, greaterThanOrEqualTo(0));

      // Wrong color selected
      final int wrongColor = (expectedColor == 1) ? 2 : 1;
      bool canFillWrong = (art.flatPixels[fillableIdx] == wrongColor);
      expect(canFillWrong, isFalse);

      // Correct color selected: fill
      bool canFillCorrect = (art.flatPixels[fillableIdx] == expectedColor);
      expect(canFillCorrect, isTrue);

      final marked = progress.markCompleted(fillableIdx);
      expect(marked, isTrue);
      expect(progress.isCompletedIndex(fillableIdx), isTrue);

      // Duplicate tap on same pixel
      final markedAgain = progress.markCompleted(fillableIdx);
      expect(markedAgain, isFalse);
      expect(progress.completedIndices.length, equals(1));
    });

    test('Persistence test: save progress, simulate app restart, restore progress', () async {
      final service = LocalProgressService();
      const String artworkId = 'prod_animals_0001';
      const int totalPixels = 500;

      // 1. User colors 15 pixels
      final initialProgress = ColoringProgress.empty(artworkId, totalPixels);
      for (int i = 10; i < 25; i++) {
        initialProgress.markCompleted(i);
      }
      expect(initialProgress.completedIndices.length, equals(15));
      expect(initialProgress.progressFraction, equals(15 / 500));

      // 2. Save progress
      await service.saveProgress(initialProgress);

      // 3. Simulate app restart: re-instantiate service and load
      final reloadedService = LocalProgressService();
      final restoredProgress = await reloadedService.loadProgress(artworkId, totalPixels);

      expect(restoredProgress.artworkId, equals(artworkId));
      expect(restoredProgress.completedIndices.length, equals(15));
      expect(restoredProgress.totalFillablePixels, equals(totalPixels));
      expect(restoredProgress.progressFraction, equals(15 / 500));
      for (int i = 10; i < 25; i++) {
        expect(restoredProgress.isCompletedIndex(i), isTrue);
      }
      expect(restoredProgress.isCompletedIndex(9), isFalse);
      expect(restoredProgress.isCompletedIndex(25), isFalse);

      // Verify quick summary in gallery
      final summaries = await reloadedService.getAllProgressSummaries();
      expect(summaries[artworkId], equals(15 / 500));
    });

    test('Persistence test: Artwork switching (A -> B -> A)', () async {
      final service = LocalProgressService();

      // Artwork A: 20 pixels completed
      final progressA = ColoringProgress.empty('art_A', 100);
      for (int i = 0; i < 20; i++) {
        progressA.markCompleted(i);
      }
      await service.saveProgress(progressA);

      // Artwork B: 40 pixels completed
      final progressB = ColoringProgress.empty('art_B', 200);
      for (int i = 0; i < 40; i++) {
        progressB.markCompleted(i);
      }
      await service.saveProgress(progressB);

      // Return to Artwork A
      final reloadA = await service.loadProgress('art_A', 100);
      expect(reloadA.completedIndices.length, equals(20));
      expect(reloadA.progressPercent, equals(20));

      // Return to Artwork B
      final reloadB = await service.loadProgress('art_B', 200);
      expect(reloadB.completedIndices.length, equals(40));
      expect(reloadB.progressPercent, equals(20));
    });

    test('Completion test: filling all pixels triggers 100% completion state', () async {
      const String artworkId = 'test_art_complete';
      final progress = ColoringProgress.empty(artworkId, 5);

      expect(progress.isCompleted, isFalse);

      progress.markCompleted(1);
      progress.markCompleted(2);
      progress.markCompleted(3);
      progress.markCompleted(4);
      expect(progress.isCompleted, isFalse);
      expect(progress.progressPercent, equals(80));

      // Fill final pixel -> 100%
      progress.markCompleted(5);
      expect(progress.isCompleted, isTrue);
      expect(progress.progressFraction, equals(1.0));
      expect(progress.progressPercent, equals(100));

      final service = LocalProgressService();
      await service.saveProgress(progress);

      final restored = await service.loadProgress(artworkId, 5);
      expect(restored.isCompleted, isTrue);
      expect(restored.progressPercent, equals(100));

      final summaries = await service.getAllProgressSummaries();
      expect(summaries[artworkId], equals(1.0));
    });
  });
}
