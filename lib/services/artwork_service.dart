import 'dart:convert';
import 'package:flutter/services.dart';
import '../models/catalog_entry.dart';
import '../models/pixel_art.dart';

/// Service for loading artwork data on demand from Flutter assets.
/// Keeps memory footprint minimal by loading only the catalog initially,
/// and individual coloring.json files only when opened by the user.
class ArtworkService {
  static const String catalogAssetPath = 'assets/dataset/catalog.json';

  /// Load catalog entries from catalog.json
  static Future<List<CatalogEntry>> loadCatalog({AssetBundle? bundle}) async {
    final assetBundle = bundle ?? rootBundle;
    final jsonStr = await assetBundle.loadString(catalogAssetPath);
    final Map<String, dynamic> data = json.decode(jsonStr) as Map<String, dynamic>;
    final rawArtworks = data['artworks'] as List<dynamic>? ?? [];

    return rawArtworks
        .map((item) => CatalogEntry.fromJson(item as Map<String, dynamic>))
        .toList();
  }

  /// Load single artwork coloring JSON by asset path
  static Future<PixelArt> loadArtwork(String dataPath, {AssetBundle? bundle}) async {
    final assetBundle = bundle ?? rootBundle;
    String cleanPath = dataPath;
    if (!cleanPath.startsWith('assets/')) {
      cleanPath = 'assets/dataset/$cleanPath';
    }

    final jsonStr = await assetBundle.loadString(cleanPath);
    final Map<String, dynamic> data = json.decode(jsonStr) as Map<String, dynamic>;
    return PixelArt.fromJson(data);
  }
}
