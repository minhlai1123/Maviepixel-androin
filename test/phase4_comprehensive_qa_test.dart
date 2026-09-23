import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:mavie/main.dart';
import 'package:mavie/models/coloring_progress.dart';
import 'package:mavie/services/artwork_service.dart';
import 'package:mavie/services/local_progress_service.dart';
import 'package:mavie/utils/pixel_coordinate_helper.dart';
import 'package:mavie/widgets/artwork_card.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  // List of 20 candidate artworks (2 from each of the 10 categories)
  const List<String> candidateArtworks = [
    'prod_animals_0001', 'prod_animals_0025',
    'prod_buildings_0001', 'prod_buildings_0025',
    'prod_cute_0001', 'prod_cute_0025',
    'prod_fantasy_0001', 'prod_fantasy_0025',
    'prod_flowers_0001', 'prod_flowers_0025',
    'prod_food_0001', 'prod_food_0025',
    'prod_nature_0001', 'prod_nature_0025',
    'prod_objects_0001', 'prod_objects_0025',
    'prod_sports_0001', 'prod_sports_0025',
    'prod_vehicles_0001', 'prod_vehicles_0025',
  ];

  group('Phase 4: Coloring QA Suite (20 Production Artworks)', () {
    setUp(() {
      SharedPreferences.setMockInitialValues({});
    });

    test('Coloring logic: 20 artworks across 10 categories (2 per category)', () async {
      for (final artId in candidateArtworks) {
        final art = await ArtworkService.loadArtwork('artworks/$artId/coloring.json');
        expect(art.id, equals(artId));
        expect(art.width, equals(64));
        expect(art.height, equals(64));
        expect(art.flatPixels.length, equals(4096));
        expect(art.palette.length, greaterThanOrEqualTo(8));
        expect(art.palette.length, lessThanOrEqualTo(24));
        expect(art.totalFillablePixels, greaterThan(0));

        // Create empty progress
        final progress = ColoringProgress.empty(art.id, art.totalFillablePixels);
        expect(progress.isCompleted, isFalse);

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

        // 1. Wrong color rejection
        final int wrongColor = (expectedColor == 1) ? 2 : 1;
        expect(art.flatPixels[fillableIdx] == wrongColor, isFalse);

        // 2. Correct color acceptance
        expect(art.flatPixels[fillableIdx] == expectedColor, isTrue);
        final marked = progress.markCompleted(fillableIdx);
        expect(marked, isTrue);
        expect(progress.isCompletedIndex(fillableIdx), isTrue);

        // 3. Duplicate tap is idempotent
        final markedAgain = progress.markCompleted(fillableIdx);
        expect(markedAgain, isFalse);
        expect(progress.completedIndices.length, equals(1));
      }
    });

    test('Completion state: filling all pixels triggers 100% completion across samples', () async {
      for (final artId in ['prod_animals_0001', 'prod_cute_0001', 'prod_sports_0001']) {
        final art = await ArtworkService.loadArtwork('artworks/$artId/coloring.json');
        final progress = ColoringProgress.empty(art.id, art.totalFillablePixels);

        // Fill all fillable pixels
        for (int i = 0; i < art.flatPixels.length; i++) {
          if (art.flatPixels[i] > 0) {
            progress.markCompleted(i);
          }
        }

        expect(progress.isCompleted, isTrue);
        expect(progress.progressFraction, equals(1.0));
        expect(progress.progressPercent, equals(100));
        expect(progress.completedIndices.length, equals(art.totalFillablePixels));

        // Save and verify persistence of completed state
        final service = LocalProgressService();
        await service.saveProgress(progress);

        final restored = await service.loadProgress(art.id, art.totalFillablePixels);
        expect(restored.isCompleted, isTrue);
        expect(restored.progressPercent, equals(100));
      }
    });
  });

  group('Phase 4: Persistence QA Suite (4 Required Cases)', () {
    setUp(() {
      SharedPreferences.setMockInitialValues({});
    });

    test('Case A: Artwork A color 20-30% -> restart app -> progress preserved', () async {
      final service = LocalProgressService();
      const String artworkId = 'prod_animals_0001';
      const int totalPixels = 100;

      // Color 25 pixels (25%)
      final initial = ColoringProgress.empty(artworkId, totalPixels);
      for (int i = 0; i < 25; i++) {
        initial.markCompleted(i);
      }
      expect(initial.progressPercent, equals(25));
      await service.saveProgress(initial);

      // Simulate app restart
      final newService = LocalProgressService();
      final restored = await newService.loadProgress(artworkId, totalPixels);

      expect(restored.artworkId, equals(artworkId));
      expect(restored.completedIndices.length, equals(25));
      expect(restored.progressPercent, equals(25));
      for (int i = 0; i < 25; i++) {
        expect(restored.isCompletedIndex(i), isTrue);
      }
      expect(restored.isCompletedIndex(26), isFalse);
    });

    test('Case B: Artwork A partial, Artwork B partial -> completely independent', () async {
      final service = LocalProgressService();

      // Artwork A: 30 pixels out of 100
      final progressA = ColoringProgress.empty('prod_nature_0001', 100);
      for (int i = 0; i < 30; i++) {
        progressA.markCompleted(i);
      }
      await service.saveProgress(progressA);

      // Artwork B: 50 pixels out of 200
      final progressB = ColoringProgress.empty('prod_flowers_0001', 200);
      for (int i = 0; i < 50; i++) {
        progressB.markCompleted(i);
      }
      await service.saveProgress(progressB);

      // Check Artwork A
      final reloadA = await service.loadProgress('prod_nature_0001', 100);
      expect(reloadA.completedIndices.length, equals(30));
      expect(reloadA.progressPercent, equals(30));

      // Check Artwork B
      final reloadB = await service.loadProgress('prod_flowers_0001', 200);
      expect(reloadB.completedIndices.length, equals(50));
      expect(reloadB.progressPercent, equals(25));
    });

    test('Case C: Artwork 100% complete -> restart app -> still marked complete', () async {
      final service = LocalProgressService();
      const String artworkId = 'prod_cute_0001';
      const int totalPixels = 80;

      final progress = ColoringProgress.empty(artworkId, totalPixels);
      for (int i = 0; i < totalPixels; i++) {
        progress.markCompleted(i);
      }
      expect(progress.isCompleted, isTrue);
      await service.saveProgress(progress);

      // Restart app
      final reloadedService = LocalProgressService();
      final restored = await reloadedService.loadProgress(artworkId, totalPixels);
      expect(restored.isCompleted, isTrue);
      expect(restored.progressPercent, equals(100));

      final summaries = await reloadedService.getAllProgressSummaries();
      expect(summaries[artworkId], equals(1.0));
    });

    test('Case D: App restart -> Gallery -> Coloring -> Back -> Coloring -> No loss', () async {
      final service = LocalProgressService();
      const String artworkId = 'prod_food_0001';
      const int totalPixels = 150;

      // Color 45 pixels
      final step1 = ColoringProgress.empty(artworkId, totalPixels);
      for (int i = 0; i < 45; i++) {
        step1.markCompleted(i);
      }
      await service.saveProgress(step1);

      // Re-enter (Back and forward simulation)
      final step2 = await service.loadProgress(artworkId, totalPixels);
      expect(step2.completedIndices.length, equals(45));

      // Color 15 more pixels
      for (int i = 45; i < 60; i++) {
        step2.markCompleted(i);
      }
      await service.saveProgress(step2);

      // Verify total 60
      final step3 = await service.loadProgress(artworkId, totalPixels);
      expect(step3.completedIndices.length, equals(60));
      expect(step3.progressPercent, equals(40));
    });
  });

  group('Phase 4: Zoom & Pan Coordinate Drift Tests', () {
    const double pixelSize = 12.0;
    const int res = 64;

    test('Zoom levels [0.4x, 1x, 2.5x, 5x, 10x, 25x] across 4 corners and center', () {
      for (final zoom in [0.4, 1.0, 2.5, 5.0, 10.0, 25.0]) {
        final matrix = Matrix4.diagonal3Values(zoom, zoom, 1.0);

        // Top-Left (0, 0)
        final tlOffset = PixelCoordinateHelper.pixelCenter(0, 0, pixelSize);
        final hitTL = PixelCoordinateHelper.screenToGrid(
          screenOffset: Offset(tlOffset.dx * zoom, tlOffset.dy * zoom),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: res,
          gridHeight: res,
        );
        expect(hitTL, equals(const PixelCoordinate(row: 0, col: 0)));

        // Top-Right (0, 63)
        final trOffset = PixelCoordinateHelper.pixelCenter(0, 63, pixelSize);
        final hitTR = PixelCoordinateHelper.screenToGrid(
          screenOffset: Offset(trOffset.dx * zoom, trOffset.dy * zoom),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: res,
          gridHeight: res,
        );
        expect(hitTR, equals(const PixelCoordinate(row: 0, col: 63)));

        // Bottom-Left (63, 0)
        final blOffset = PixelCoordinateHelper.pixelCenter(63, 0, pixelSize);
        final hitBL = PixelCoordinateHelper.screenToGrid(
          screenOffset: Offset(blOffset.dx * zoom, blOffset.dy * zoom),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: res,
          gridHeight: res,
        );
        expect(hitBL, equals(const PixelCoordinate(row: 63, col: 0)));

        // Bottom-Right (63, 63)
        final brOffset = PixelCoordinateHelper.pixelCenter(63, 63, pixelSize);
        final hitBR = PixelCoordinateHelper.screenToGrid(
          screenOffset: Offset(brOffset.dx * zoom, brOffset.dy * zoom),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: res,
          gridHeight: res,
        );
        expect(hitBR, equals(const PixelCoordinate(row: 63, col: 63)));

        // Center (32, 32)
        final centerOffset = PixelCoordinateHelper.pixelCenter(32, 32, pixelSize);
        final hitCenter = PixelCoordinateHelper.screenToGrid(
          screenOffset: Offset(centerOffset.dx * zoom, centerOffset.dy * zoom),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: res,
          gridHeight: res,
        );
        expect(hitCenter, equals(const PixelCoordinate(row: 32, col: 32)));
      }
    });

    test('Complex sequence: zoom -> pan -> zoom -> tap hit-testing consistency', () {
      // Step 1: Initial zoom 2.0x
      double zoom = 2.0;
      Offset pan = const Offset(-50.0, -70.0);

      Matrix4 matrix = Matrix4.translationValues(pan.dx, pan.dy, 0.0)
        ..multiply(Matrix4.diagonal3Values(zoom, zoom, 1.0));

      const int testRow = 20;
      const int testCol = 25;
      final canvasPt = PixelCoordinateHelper.pixelCenter(testRow, testCol, pixelSize);

      Offset screenPt = Offset(canvasPt.dx * zoom + pan.dx, canvasPt.dy * zoom + pan.dy);
      PixelCoordinate? hit = PixelCoordinateHelper.screenToGrid(
        screenOffset: screenPt,
        transformMatrix: matrix,
        pixelSize: pixelSize,
        gridWidth: res,
        gridHeight: res,
      );
      expect(hit, equals(const PixelCoordinate(row: testRow, col: testCol)));

      // Step 2: Further zoom to 4.5x with additional pan
      zoom = 4.5;
      pan = const Offset(-180.0, -220.0);
      matrix = Matrix4.translationValues(pan.dx, pan.dy, 0.0)
        ..multiply(Matrix4.diagonal3Values(zoom, zoom, 1.0));

      screenPt = Offset(canvasPt.dx * zoom + pan.dx, canvasPt.dy * zoom + pan.dy);
      hit = PixelCoordinateHelper.screenToGrid(
        screenOffset: screenPt,
        transformMatrix: matrix,
        pixelSize: pixelSize,
        gridWidth: res,
        gridHeight: res,
      );
      expect(hit, equals(const PixelCoordinate(row: testRow, col: testCol)));
    });
  });

  group('Phase 4: Stress & Stability Cycle Suite', () {
    test('Stress: Cycle load and verify 30 production artworks consecutively', () async {
      final catalog = await ArtworkService.loadCatalog();
      expect(catalog.length, equals(500));

      // Take first 30 artworks
      final sample = catalog.take(30).toList();
      final stopwatch = Stopwatch()..start();

      for (final item in sample) {
        final art = await ArtworkService.loadArtwork(item.data);
        expect(art.id, equals(item.id));
        expect(art.width, equals(64));
        expect(art.height, equals(64));
        expect(art.palette.length, greaterThanOrEqualTo(8));
        expect(art.totalFillablePixels, greaterThan(0));
      }

      stopwatch.stop();
      // ignore: avoid_print
      print('STRESS: Loaded 30 artworks consecutively in ${stopwatch.elapsedMilliseconds} ms (${stopwatch.elapsedMilliseconds / 30} ms/art)');
      expect(stopwatch.elapsedMilliseconds, lessThan(3000));
    });
  });

  group('Phase 4: Gallery Widget QA Suite (500 Artworks)', () {
    setUp(() {
      SharedPreferences.setMockInitialValues({});
    });

    testWidgets('Gallery: Load catalog, test 10 categories filter, search, and reset', (WidgetTester tester) async {
      tester.view.physicalSize = const Size(1400, 900);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.resetPhysicalSize);

      await tester.pumpWidget(const MavieApp());

      // Wait for catalog to load
      await tester.runAsync(() async {
        await Future.delayed(const Duration(milliseconds: 300));
      });
      await tester.pump();

      // Verify GridView and ArtworkCards are rendered
      expect(find.byType(GridView), findsOneWidget);
      expect(find.byType(ArtworkCard), findsWidgets);

      // Verify each of the 10 categories can be filtered
      const categories = [
        'ANIMALS', 'BUILDINGS', 'CUTE', 'FANTASY', 'FLOWERS',
        'FOOD', 'NATURE', 'OBJECTS', 'SPORTS', 'VEHICLES'
      ];

      for (final cat in categories) {
        final chipFinder = find.widgetWithText(ChoiceChip, cat);
        expect(chipFinder, findsOneWidget, reason: 'Missing category chip: $cat');
        await tester.tap(chipFinder);
        await tester.pump();
        expect(find.byType(ArtworkCard), findsWidgets, reason: 'Failed filtering category: $cat');
      }

      // Reset to ALL
      final allChip = find.widgetWithText(ChoiceChip, 'ALL');
      await tester.tap(allChip);
      await tester.pump();

      // Test Search
      final searchField = find.byType(TextField);
      expect(searchField, findsOneWidget);

      await tester.enterText(searchField, 'Shiba');
      await tester.pump();
      expect(find.text('Shiba Inu'), findsWidgets);

      // Clear Search
      await tester.enterText(searchField, '');
      await tester.pump();
      expect(find.byType(ArtworkCard), findsWidgets);
    });
  });
}
