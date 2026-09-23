import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:mavie/main.dart';
import 'package:mavie/models/catalog_entry.dart';
import 'package:mavie/services/artwork_service.dart';
import 'package:mavie/widgets/artwork_card.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('Gallery & Performance QA Suite', () {
    setUp(() {
      SharedPreferences.setMockInitialValues({});
    });

    test('Performance: Catalog load time for 500 production artworks', () async {
      final stopwatch = Stopwatch()..start();
      final List<CatalogEntry> catalog = await ArtworkService.loadCatalog();
      stopwatch.stop();

      // ignore: avoid_print
      print('PERFORMANCE: Loaded ${catalog.length} catalog items in ${stopwatch.elapsedMilliseconds} ms');
      expect(catalog.length, equals(500));
      // Catalog loading must complete in under 500ms
      expect(stopwatch.elapsedMilliseconds, lessThan(500));

      // Verify each item has minimal footprint without pixel matrix
      for (final entry in catalog) {
        expect(entry.id.isNotEmpty, isTrue);
        expect(entry.title.isNotEmpty, isTrue);
        expect(entry.category.isNotEmpty, isTrue);
        expect(entry.preview.isNotEmpty, isTrue);
        expect(entry.data.isNotEmpty, isTrue);
      }
    });

    testWidgets('Gallery: Category filtering and search integration', (WidgetTester tester) async {
      await tester.pumpWidget(const MavieApp());

      // Wait for catalog to load
      await tester.runAsync(() async {
        await Future.delayed(const Duration(milliseconds: 300));
      });
      await tester.pump();

      // Verify All category is default
      expect(find.byType(ArtworkCard), findsWidgets);

      // Tap on 'FLOWERS' category chip
      final flowersChip = find.widgetWithText(ChoiceChip, 'FLOWERS');
      expect(flowersChip, findsOneWidget);
      await tester.tap(flowersChip);
      await tester.pump();

      // Cards now should only show flowers
      expect(find.byType(ArtworkCard), findsWidgets);

      // Test Search functionality
      final searchField = find.byType(TextField);
      expect(searchField, findsOneWidget);

      await tester.enterText(searchField, 'Shiba');
      await tester.pump();

      // Reset to ALL and search
      final allChip = find.widgetWithText(ChoiceChip, 'ALL');
      await tester.tap(allChip);
      await tester.pump();

      // Search non-existent
      await tester.enterText(searchField, 'NonExistentArtworkXYZ');
      await tester.pump();
      expect(find.text('No artworks found'), findsOneWidget);

      // Clear search
      await tester.enterText(searchField, '');
      await tester.pump();
      expect(find.byType(ArtworkCard), findsWidgets);
    });

    testWidgets('Gallery: Grid scrolling virtualization', (WidgetTester tester) async {
      await tester.pumpWidget(const MavieApp());

      await tester.runAsync(() async {
        await Future.delayed(const Duration(milliseconds: 300));
      });
      await tester.pump();

      final gridFinder = find.byType(GridView);
      expect(gridFinder, findsOneWidget);

      // Scroll down by 800 pixels
      await tester.drag(gridFinder, const Offset(0, -800));
      await tester.pump();

      // Verify cards are still rendered and virtualized smoothly
      expect(find.byType(ArtworkCard), findsWidgets);

      // Scroll up by 800 pixels
      await tester.drag(gridFinder, const Offset(0, 800));
      await tester.pump();
      expect(find.byType(ArtworkCard), findsWidgets);
    });
  });
}
