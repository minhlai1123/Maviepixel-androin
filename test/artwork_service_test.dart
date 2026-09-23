import 'package:flutter_test/flutter_test.dart';
import 'package:mavie/services/artwork_service.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('ArtworkService & Production Artworks Tests', () {
    test('Load catalog.json successfully with 500 production artworks', () async {
      final catalog = await ArtworkService.loadCatalog();
      expect(catalog.length, equals(500));

      final ids = catalog.map((e) => e.id).toSet();
      // Verify pilot artworks
      expect(ids, contains('prod_animals_0001'));
      expect(ids, contains('prod_animals_0002'));
      expect(ids, contains('prod_nature_0001'));
      expect(ids, contains('prod_flowers_0001'));
      expect(ids, contains('prod_vehicles_0001'));
      expect(ids, contains('prod_food_0001'));
      expect(ids, contains('prod_buildings_0001'));
      expect(ids, contains('prod_sports_0001'));
      expect(ids, contains('prod_fantasy_0001'));
      expect(ids, contains('prod_cute_0001'));

      // Verify Phase 3.1 artworks
      expect(ids, contains('prod_animals_0005'));
      expect(ids, contains('prod_nature_0005'));
      expect(ids, contains('prod_flowers_0005'));
      expect(ids, contains('prod_vehicles_0005'));
      expect(ids, contains('prod_food_0005'));
      expect(ids, contains('prod_buildings_0005'));
      expect(ids, contains('prod_sports_0005'));
      expect(ids, contains('prod_fantasy_0005'));
      expect(ids, contains('prod_cute_0005'));
      expect(ids, contains('prod_objects_0001'));
      expect(ids, contains('prod_objects_0005'));

      // Verify Phase 3.2 artworks (0006 to 0010)
      expect(ids, contains('prod_animals_0010'));
      expect(ids, contains('prod_nature_0010'));
      expect(ids, contains('prod_flowers_0010'));
      expect(ids, contains('prod_vehicles_0010'));
      expect(ids, contains('prod_food_0010'));
      expect(ids, contains('prod_buildings_0010'));
      expect(ids, contains('prod_sports_0010'));
      expect(ids, contains('prod_fantasy_0010'));
      expect(ids, contains('prod_cute_0010'));
      expect(ids, contains('prod_objects_0010'));

      // Verify Phase 3.3 artworks (0011 to 0050)
      expect(ids, contains('prod_animals_0050'));
      expect(ids, contains('prod_nature_0050'));
      expect(ids, contains('prod_flowers_0050'));
      expect(ids, contains('prod_vehicles_0050'));
      expect(ids, contains('prod_food_0050'));
      expect(ids, contains('prod_buildings_0050'));
      expect(ids, contains('prod_sports_0050'));
      expect(ids, contains('prod_fantasy_0050'));
      expect(ids, contains('prod_cute_0050'));
      expect(ids, contains('prod_objects_0050'));

      // Check all 10 categories are represented with 50 artworks each
      final categories = catalog.map((e) => e.category).toList();
      for (final cat in [
        'animals', 'nature', 'flowers', 'vehicles', 'food',
        'buildings', 'sports', 'fantasy', 'cute', 'objects'
      ]) {
        expect(categories.where((c) => c == cat).length, equals(50));
      }

      final shiba = catalog.firstWhere((e) => e.id == 'prod_animals_0001');
      expect(shiba.title, equals('Shiba Inu'));
      expect(shiba.category, equals('animals'));
      expect(shiba.width, equals(64));
      expect(shiba.height, equals(64));
    });

    test('Load prod_animals_0001 (Shiba Inu) coloring.json', () async {
      final shiba = await ArtworkService.loadArtwork('artworks/prod_animals_0001/coloring.json');
      expect(shiba.id, equals('prod_animals_0001'));
      expect(shiba.title, equals('Shiba Inu'));
      expect(shiba.width, equals(64));
      expect(shiba.height, equals(64));
      expect(shiba.flatPixels.length, equals(64 * 64));
      expect(shiba.palette.length, equals(13));
      expect(shiba.totalFillablePixels, greaterThan(0));
    });

    test('Load prod_nature_0001 (Fuji Sunset) coloring.json', () async {
      final fuji = await ArtworkService.loadArtwork('artworks/prod_nature_0001/coloring.json');
      expect(fuji.id, equals('prod_nature_0001'));
      expect(fuji.title, equals('Fuji Sunset'));
      expect(fuji.width, equals(64));
      expect(fuji.height, equals(64));
      expect(fuji.flatPixels.length, equals(64 * 64));
      expect(fuji.palette.length, equals(15));
      expect(fuji.totalFillablePixels, greaterThan(0));
    });

    test('Load prod_flowers_0001 (Cherry Blossom) coloring.json', () async {
      final sakura = await ArtworkService.loadArtwork('artworks/prod_flowers_0001/coloring.json');
      expect(sakura.id, equals('prod_flowers_0001'));
      expect(sakura.title, equals('Cherry Blossom'));
      expect(sakura.width, equals(64));
      expect(sakura.height, equals(64));
      expect(sakura.flatPixels.length, equals(64 * 64));
      expect(sakura.palette.length, equals(13));
      expect(sakura.totalFillablePixels, greaterThan(0));
    });
  });
}
