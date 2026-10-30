import 'dart:typed_data';
import 'palette_color.dart';

/// Represents a pixel artwork loaded for coloring.
/// Uses a flat Uint16List memory representation: index = row * width + column.
/// 0 represents background / non-fillable pixel.
/// 1+ represents the PaletteColor id.
class PixelArt {
  final String id;
  final String title;
  final String category;
  final int width;
  final int height;
  final List<PaletteColor> palette;
  final Uint16List flatPixels;
  final int totalFillablePixels;
  final Map<int, int> colorCounts; // colorId -> total fillable pixel count

  PixelArt({
    required this.id,
    required this.title,
    required this.category,
    required this.width,
    required this.height,
    required this.palette,
    required this.flatPixels,
    required this.totalFillablePixels,
    required this.colorCounts,
  });

  /// Parse from coloring.json format.
  /// Handles both 2D array [row][col] and flat array.
  factory PixelArt.fromJson(Map<String, dynamic> json) {
    final id = json['id'] as String? ?? 'unknown';
    final title = json['title'] as String? ?? 'Untitled';
    final category = json['category'] as String? ?? 'general';
    final width = json['width'] as int;
    final height = json['height'] as int;

    final rawPalette = json['palette'] as List<dynamic>? ?? [];
    final palette = rawPalette
        .map((p) => PaletteColor.fromJson(p as Map<String, dynamic>))
        .toList();

    final flat = Uint16List(width * height);
    final rawPixels = json['pixels'] as List<dynamic>;

    int fillableCount = 0;
    final counts = <int, int>{};

    if (rawPixels.isNotEmpty && rawPixels[0] is List) {
      // 2D row-column matrix
      for (int r = 0; r < height && r < rawPixels.length; r++) {
        final rowList = rawPixels[r] as List<dynamic>;
        for (int c = 0; c < width && c < rowList.length; c++) {
          final colorId = (rowList[c] as num).toInt();
          final idx = r * width + c;
          flat[idx] = colorId;
          if (colorId > 0) {
            fillableCount++;
            counts[colorId] = (counts[colorId] ?? 0) + 1;
          }
        }
      }
    } else {
      // 1D flat array
      for (int i = 0; i < flat.length && i < rawPixels.length; i++) {
        final colorId = (rawPixels[i] as num).toInt();
        flat[i] = colorId;
        if (colorId > 0) {
          fillableCount++;
          counts[colorId] = (counts[colorId] ?? 0) + 1;
        }
      }
    }

    return PixelArt(
      id: id,
      title: title,
      category: category,
      width: width,
      height: height,
      palette: palette,
      flatPixels: flat,
      totalFillablePixels: fillableCount,
      colorCounts: counts,
    );
  }

  /// Get color ID at given (row, col)
  int getPixel(int row, int col) {
    if (row < 0 || row >= height || col < 0 || col >= width) return 0;
    return flatPixels[row * width + col];
  }

  /// Get index for (row, col)
  int getIndex(int row, int col) => row * width + col;

  /// Find PaletteColor by id
  PaletteColor? findPaletteColor(int id) {
    for (final c in palette) {
      if (c.id == id) return c;
    }
    return null;
  }
}
