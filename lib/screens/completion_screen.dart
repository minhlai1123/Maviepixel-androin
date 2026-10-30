import 'package:flutter/material.dart';
import '../models/pixel_art.dart';

/// Screen displayed upon 100% completion of an artwork.
/// Features a celebratory completion card and full preview.
class CompletionScreen extends StatelessWidget {
  final PixelArt artwork;
  final VoidCallback onBackToGallery;

  const CompletionScreen({
    super.key,
    required this.artwork,
    required this.onBackToGallery,
  });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF9FAFB),
      appBar: AppBar(
        title: const Text('Completed!'),
        centerTitle: true,
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: onBackToGallery,
        ),
      ),
      body: SafeArea(
        child: LayoutBuilder(
          builder: (context, constraints) {
            return SingleChildScrollView(
              padding: const EdgeInsets.symmetric(horizontal: 24.0, vertical: 16.0),
              child: ConstrainedBox(
                constraints: BoxConstraints(minHeight: constraints.maxHeight - 32),
                child: IntrinsicHeight(
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      const Spacer(),
                      // Celebration badge
                      Container(
                        width: 72,
                        height: 72,
                        decoration: BoxDecoration(
                          color: const Color(0xFF10B981),
                          shape: BoxShape.circle,
                          boxShadow: [
                            BoxShadow(
                              color: const Color(0xFF10B981).withValues(alpha: 0.3),
                              blurRadius: 12,
                              spreadRadius: 2,
                            ),
                          ],
                        ),
                        child: const Center(
                          child: Text('🎉', style: TextStyle(fontSize: 36)),
                        ),
                      ),
                      const SizedBox(height: 16),
                      const Text(
                        'Artwork Completed!',
                        style: TextStyle(
                          fontSize: 24,
                          fontWeight: FontWeight.bold,
                          color: Color(0xFF111827),
                        ),
                      ),
                      const SizedBox(height: 8),
                      Text(
                        '${artwork.title} • 100%',
                        style: const TextStyle(
                          fontSize: 16,
                          color: Color(0xFF10B981),
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                      const SizedBox(height: 6),
                      Text(
                        '${artwork.width}×${artwork.height} • ${artwork.palette.length} colors • ${artwork.totalFillablePixels} pixels',
                        style: TextStyle(
                          fontSize: 12,
                          color: Colors.grey.shade600,
                          fontWeight: FontWeight.w500,
                        ),
                      ),
                      const SizedBox(height: 20),

                      // Fully completed artwork preview rendered via CustomPainter
                      Container(
                        width: 240,
                        height: 240,
                        decoration: BoxDecoration(
                          color: Colors.white,
                          borderRadius: BorderRadius.circular(16),
                          boxShadow: [
                            BoxShadow(
                              color: Colors.black.withValues(alpha: 0.08),
                              blurRadius: 16,
                              offset: const Offset(0, 4),
                            ),
                          ],
                        ),
                        padding: const EdgeInsets.all(12),
                        child: ClipRRect(
                          borderRadius: BorderRadius.circular(8),
                          child: CustomPaint(
                            painter: _FinishedArtPainter(artwork: artwork),
                            size: const Size(216, 216),
                          ),
                        ),
                      ),
                      const Spacer(),

                      // Action button
                      SizedBox(
                        width: double.infinity,
                        height: 52,
                        child: ElevatedButton.icon(
                          style: ElevatedButton.styleFrom(
                            backgroundColor: const Color(0xFF2563EB),
                            foregroundColor: Colors.white,
                            shape: RoundedRectangleBorder(
                              borderRadius: BorderRadius.circular(14),
                            ),
                            elevation: 0,
                          ),
                          icon: const Icon(Icons.grid_view_rounded),
                          label: const Text(
                            'Back to Gallery',
                            style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                          ),
                          onPressed: onBackToGallery,
                        ),
                      ),
                      const SizedBox(height: 16),
                    ],
                  ),
                ),
              ),
            );
          },
        ),
      ),
    );
  }
}

/// Custom painter to render the final artwork without grid lines or numbers
class _FinishedArtPainter extends CustomPainter {
  final PixelArt artwork;

  _FinishedArtPainter({required this.artwork});

  @override
  void paint(Canvas canvas, Size size) {
    final double pixelW = size.width / artwork.width;
    final double pixelH = size.height / artwork.height;

    final Map<int, Paint> palettePaints = {};
    for (final pc in artwork.palette) {
      palettePaints[pc.id] = Paint()..color = pc.color;
    }

    for (int r = 0; r < artwork.height; r++) {
      final double top = r * pixelH;
      for (int c = 0; c < artwork.width; c++) {
        final double left = c * pixelW;
        final int colorId = artwork.getPixel(r, c);
        if (colorId == 0) continue;

        final paint = palettePaints[colorId];
        if (paint != null) {
          canvas.drawRect(Rect.fromLTWH(left, top, pixelW, pixelH), paint);
        }
      }
    }
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => false;
}
