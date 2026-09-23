import 'package:flutter/material.dart';
import '../models/pixel_art.dart';

/// High-performance CustomPainter for rendering pixel art coloring grid.
/// Renders thousands of pixels efficiently using direct Canvas operations.
/// Does NOT create individual Flutter widgets per pixel.
class PixelPainter extends CustomPainter {
  final PixelArt art;
  final Set<int> completedIndices;
  final int selectedColorId;
  final double pixelSize;
  final double currentScale; // Viewport scale from InteractiveViewer

  // Cached paints for performance
  static final Paint _bgPaint = Paint()..color = const Color(0xFFF0F0F0);
  static final Paint _highlightPaint = Paint()
    ..color = const Color(0xFFE2E8F0)
    ..style = PaintingStyle.fill;
  static final Paint _highlightBorderPaint = Paint()
    ..color = const Color(0xFF3B82F6)
    ..style = PaintingStyle.stroke
    ..strokeWidth = 1.0;
  static final Paint _gridLinePaint = Paint()
    ..color = const Color(0xFFD1D5DB)
    ..style = PaintingStyle.stroke
    ..strokeWidth = 0.5;

  PixelPainter({
    required this.art,
    required this.completedIndices,
    required this.selectedColorId,
    required this.pixelSize,
    required this.currentScale,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final int width = art.width;
    final int height = art.height;
    final double effectivePixelSize = pixelSize * currentScale;
    final bool showNumbers = effectivePixelSize >= 14.0;
    final bool showGrid = effectivePixelSize >= 6.0;

    // Cache color paints
    final Map<int, Paint> colorPaints = {};
    for (final pc in art.palette) {
      colorPaints[pc.id] = Paint()..color = pc.color;
    }

    // Iterate through all pixels
    for (int r = 0; r < height; r++) {
      final double top = r * pixelSize;
      for (int c = 0; c < width; c++) {
        final double left = c * pixelSize;
        final int index = r * width + c;
        final int colorId = art.flatPixels[index];

        if (colorId == 0) {
          // Background/empty pixel: leave transparent or draw clean empty space
          continue;
        }

        final Rect rect = Rect.fromLTWH(left, top, pixelSize, pixelSize);

        if (completedIndices.contains(index)) {
          // Pixel completed: paint in final palette color
          final paint = colorPaints[colorId] ?? _bgPaint;
          canvas.drawRect(rect, paint);
        } else {
          // Pixel uncolored
          final bool isSelected = (colorId == selectedColorId);

          if (isSelected) {
            canvas.drawRect(rect, _highlightPaint);
            if (showGrid) {
              canvas.drawRect(rect, _highlightBorderPaint);
            }
          } else {
            canvas.drawRect(rect, _bgPaint);
            if (showGrid) {
              canvas.drawRect(rect, _gridLinePaint);
            }
          }

          // Draw number text if zoomed in enough
          if (showNumbers) {
            _drawNumber(canvas, colorId, rect, isSelected);
          }
        }
      }
    }
  }

  void _drawNumber(Canvas canvas, int colorId, Rect rect, bool isSelected) {
    // Lookup or build TextPainter
    final fontSize = (rect.width * 0.52).clamp(7.0, 18.0);
    final tp = _getTextPainter(colorId, fontSize, isSelected);

    final offset = Offset(
      rect.left + (rect.width - tp.width) / 2,
      rect.top + (rect.height - tp.height) / 2,
    );
    tp.paint(canvas, offset);
  }

  TextPainter _getTextPainter(int colorId, double fontSize, bool isSelected) {
    // Generate text painter for number
    final text = '$colorId';
    final textColor = isSelected ? const Color(0xFF1D4ED8) : const Color(0xFF6B7280);
    final span = TextSpan(
      text: text,
      style: TextStyle(
        color: textColor,
        fontSize: fontSize,
        fontWeight: isSelected ? FontWeight.bold : FontWeight.w600,
        height: 1.0,
      ),
    );
    final tp = TextPainter(
      text: span,
      textDirection: TextDirection.ltr,
      textAlign: TextAlign.center,
    );
    tp.layout();
    return tp;
  }

  @override
  bool shouldRepaint(covariant PixelPainter oldDelegate) {
    return oldDelegate.completedIndices.length != completedIndices.length ||
        oldDelegate.selectedColorId != selectedColorId ||
        oldDelegate.currentScale != currentScale ||
        oldDelegate.pixelSize != pixelSize ||
        oldDelegate.art != art;
  }
}
