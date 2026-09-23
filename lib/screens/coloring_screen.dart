import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../models/pixel_art.dart';
import '../models/coloring_progress.dart';
import '../services/artwork_service.dart';
import '../services/local_progress_service.dart';
import '../utils/pixel_coordinate_helper.dart';
import '../widgets/pixel_canvas.dart';
import '../widgets/color_palette.dart';
import '../widgets/progress_bar.dart';
import 'completion_screen.dart';

/// Interactive Coloring Screen where the user zooms, pans, and taps pixels
/// to color by number.
class ColoringScreen extends StatefulWidget {
  final String dataAssetPath;
  final String artworkId;

  const ColoringScreen({
    super.key,
    required this.dataAssetPath,
    required this.artworkId,
  });

  @override
  State<ColoringScreen> createState() => _ColoringScreenState();
}

class _ColoringScreenState extends State<ColoringScreen> {
  final LocalProgressService _progressService = LocalProgressService();
  final TransformationController _transformController = TransformationController();

  PixelArt? _art;
  ColoringProgress? _progress;
  int _selectedColorId = 1;
  double _currentScale = 1.0;
  bool _isLoading = true;
  String? _errorMessage;

  // Base dimension for pixels on canvas
  static const double _basePixelSize = 12.0;

  // Hit-boundary padding around canvas to easily capture taps near outside edges
  static const double _canvasHitPadding = 24.0;

  // Flag to ensure auto-centering transform is calculated once upon initial layout
  bool _isTransformInitialized = false;

  // Pointer tracking for rock-solid tap detection without gesture arena interference
  int? _activePointerId;
  Offset? _pointerDownLocal;
  Offset? _pointerDownGlobal;
  DateTime? _pointerDownTime;
  double _pointerMaxMoveDistance = 0.0;

  // Touch slop threshold in logical screen pixels (thumb taps naturally shift up to ~28dp)
  static const double _maxTapSlop = 28.0;
  // Maximum duration for a standard tap (1200 ms)
  static const int _maxTapDurationMs = 1200;

  @override
  void initState() {
    super.initState();
    _transformController.addListener(_onTransformChanged);
    _loadArtworkAndProgress();
  }

  @override
  void dispose() {
    _transformController.removeListener(_onTransformChanged);
    _transformController.dispose();
    super.dispose();
  }

  void _onTransformChanged() {
    final double scale = _transformController.value.getMaxScaleOnAxis();
    if ((scale - _currentScale).abs() > 0.05) {
      setState(() {
        _currentScale = scale;
      });
    }
  }

  Future<void> _loadArtworkAndProgress() async {
    try {
      final art = await ArtworkService.loadArtwork(widget.dataAssetPath);
      final progress = await _progressService.loadProgress(
        widget.artworkId,
        art.totalFillablePixels,
      );

      // Select first color that has uncolored pixels
      int initialColorId = art.palette.isNotEmpty ? art.palette.first.id : 1;
      for (final pc in art.palette) {
        final totalForColor = art.colorCounts[pc.id] ?? 0;
        final completedForColor = _countCompletedForColor(art, progress, pc.id);
        if (completedForColor < totalForColor) {
          initialColorId = pc.id;
          break;
        }
      }

      if (mounted) {
        setState(() {
          _art = art;
          _progress = progress;
          _selectedColorId = initialColorId;
          _isLoading = false;
        });
      }
    } catch (e) {
      if (mounted) {
        setState(() {
          _errorMessage = 'Failed to load artwork: $e';
          _isLoading = false;
        });
      }
    }
  }

  int _countCompletedForColor(PixelArt art, ColoringProgress progress, int colorId) {
    int count = 0;
    for (final index in progress.completedIndices) {
      if (index >= 0 && index < art.flatPixels.length && art.flatPixels[index] == colorId) {
        count++;
      }
    }
    return count;
  }

  Map<int, int> _calculateRemainingCounts() {
    if (_art == null || _progress == null) return {};
    final counts = <int, int>{};

    for (final pc in _art!.palette) {
      final total = _art!.colorCounts[pc.id] ?? 0;
      counts[pc.id] = total;
    }

    for (final idx in _progress!.completedIndices) {
      if (idx >= 0 && idx < _art!.flatPixels.length) {
        final cid = _art!.flatPixels[idx];
        if (counts.containsKey(cid)) {
          counts[cid] = (counts[cid]! - 1).clamp(0, 999999);
        }
      }
    }

    return counts;
  }

  void _onPointerDown(PointerDownEvent event) {
    if (_activePointerId == null) {
      _activePointerId = event.pointer;
      // Convert listener local position to canvas coordinates by subtracting hit-padding
      _pointerDownLocal = event.localPosition - const Offset(_canvasHitPadding, _canvasHitPadding);
      _pointerDownGlobal = event.position;
      _pointerDownTime = DateTime.now();
      _pointerMaxMoveDistance = 0.0;
    } else {
      // Second finger placed down: pinch-to-zoom or multi-touch gesture in progress.
      // Cancel tap recognition so releasing pinch will never color a pixel.
      _activePointerId = null;
      _pointerDownLocal = null;
      _pointerDownGlobal = null;
      _pointerDownTime = null;
    }
  }

  void _onPointerMove(PointerMoveEvent event) {
    if (_activePointerId == event.pointer && _pointerDownGlobal != null) {
      final double moveDist = (event.position - _pointerDownGlobal!).distance;
      if (moveDist > _pointerMaxMoveDistance) {
        _pointerMaxMoveDistance = moveDist;
      }
    }
  }

  void _onPointerUp(PointerUpEvent event) {
    if (_activePointerId != event.pointer) return;

    final Offset? tapCanvas = _pointerDownLocal;
    final Offset? downGlobal = _pointerDownGlobal;
    final DateTime? downTime = _pointerDownTime;
    final double maxMove = _pointerMaxMoveDistance;

    // Reset tracking state
    _activePointerId = null;
    _pointerDownLocal = null;
    _pointerDownGlobal = null;
    _pointerDownTime = null;
    _pointerMaxMoveDistance = 0.0;

    if (tapCanvas == null || downGlobal == null || downTime == null) return;

    final double endMove = (event.position - downGlobal).distance;
    final double totalMove = math.max(maxMove, endMove);
    final Duration elapsed = DateTime.now().difference(downTime);

    // If movement on screen is within tap slop and duration is <= 500ms, it is a valid tap!
    if (totalMove <= _maxTapSlop && elapsed.inMilliseconds <= _maxTapDurationMs) {
      _handleTapAtCanvasOffset(tapCanvas);
    }
  }

  void _onPointerCancel(PointerCancelEvent event) {
    if (_activePointerId == event.pointer) {
      _activePointerId = null;
      _pointerDownLocal = null;
      _pointerDownGlobal = null;
      _pointerDownTime = null;
      _pointerMaxMoveDistance = 0.0;
    }
  }

  void _handleTapAtCanvasOffset(Offset canvasOffset) {
    if (_art == null || _progress == null) return;

    final int width = _art!.width;
    final int height = _art!.height;

    // 1. Direct hit testing:
    final PixelCoordinate? directCoord = PixelCoordinateHelper.canvasToGrid(
      canvasOffset: canvasOffset,
      pixelSize: _basePixelSize,
      gridWidth: width,
      gridHeight: height,
    );

    if (directCoord != null) {
      final int targetColorId = _art!.getPixel(directCoord.row, directCoord.col);
      final int directIndex = directCoord.toIndex(width);

      if (targetColorId == _selectedColorId && !_progress!.isCompletedIndex(directIndex)) {
        // Direct hit on uncolored target pixel: fill immediately!
        _fillPixel(directIndex);
        return;
      }
    }

    // 2. Fuzzy Hit-Testing / Neighbor Snapping:
    // When tapping on small pixels (or near boundaries, or on transparent borders,
    // or slightly landing on already completed cells), search the 5x5 neighborhood
    // around the tap for an uncompleted cell of _selectedColorId.
    final int centerCol = (canvasOffset.dx / _basePixelSize).floor().clamp(0, width - 1);
    final int centerRow = (canvasOffset.dy / _basePixelSize).floor().clamp(0, height - 1);

    // Max snap distance: at most 1.5x pixelSize (within adjacent neighbor reach)
    // and at least 26 screen logical pixels converted to canvas units.
    final double maxSnapDist = math.min(
      _basePixelSize * 1.5,
      math.max(_basePixelSize * 0.85, 26.0 / _currentScale),
    );

    int? bestIndex;
    double minDistance = double.infinity;

    final int startR = math.max(0, centerRow - 2);
    final int endR = math.min(height - 1, centerRow + 2);
    final int startC = math.max(0, centerCol - 2);
    final int endC = math.min(width - 1, centerCol + 2);

    for (int r = startR; r <= endR; r++) {
      for (int c = startC; c <= endC; c++) {
        final int colorId = _art!.getPixel(r, c);
        final int idx = r * width + c;

        if (colorId == _selectedColorId && !_progress!.isCompletedIndex(idx)) {
          // Bounding box of pixel cell (r, c)
          final double cellLeft = c * _basePixelSize;
          final double cellTop = r * _basePixelSize;
          final double cellRight = cellLeft + _basePixelSize;
          final double cellBottom = cellTop + _basePixelSize;

          double dx = 0.0;
          if (canvasOffset.dx < cellLeft) {
            dx = cellLeft - canvasOffset.dx;
          } else if (canvasOffset.dx > cellRight) {
            dx = canvasOffset.dx - cellRight;
          }

          double dy = 0.0;
          if (canvasOffset.dy < cellTop) {
            dy = cellTop - canvasOffset.dy;
          } else if (canvasOffset.dy > cellBottom) {
            dy = canvasOffset.dy - cellBottom;
          }

          final double dist = math.sqrt(dx * dx + dy * dy);
          if (dist < minDistance) {
            minDistance = dist;
            bestIndex = idx;
          }
        }
      }
    }

    if (bestIndex != null && minDistance <= maxSnapDist) {
      // Snapped to neighboring target pixel within comfortable fingertip tolerance!
      _fillPixel(bestIndex);
      return;
    }

    // 3. Tap was not near any target pixel.
    // If user tapped directly on another valid artwork color (not 0), provide subtle error vibration.
    if (directCoord != null) {
      final int directColor = _art!.getPixel(directCoord.row, directCoord.col);
      if (directColor != 0 && directColor != _selectedColorId) {
        HapticFeedback.lightImpact();
      }
    }
  }

  void _fillPixel(int index) {
    final bool newlyMarked = _progress!.markCompleted(index);
    if (!newlyMarked) return;

    HapticFeedback.selectionClick();
    _progressService.saveProgress(_progress!);
    setState(() {});

    // Check if current color is completed, then auto-advance to next unfinished color
    final remaining = _calculateRemainingCounts();
    if ((remaining[_selectedColorId] ?? 0) == 0) {
      for (final pc in _art!.palette) {
        if ((remaining[pc.id] ?? 0) > 0) {
          setState(() {
            _selectedColorId = pc.id;
          });
          break;
        }
      }
    }

    // Check if full artwork is 100% completed
    if (_progress!.isCompleted) {
      HapticFeedback.mediumImpact();
      Navigator.of(context).pushReplacement(
        MaterialPageRoute(
          builder: (ctx) => CompletionScreen(
            artwork: _art!,
            onBackToGallery: () => Navigator.of(ctx).pop(),
          ),
        ),
      );
    }
  }

  void _initTransformIfNeeded(BoxConstraints constraints, double canvasWidth, double canvasHeight) {
    if (_isTransformInitialized || canvasWidth <= 0 || canvasHeight <= 0) return;
    _isTransformInitialized = true;

    final double totalW = canvasWidth + 2 * _canvasHitPadding;
    final double totalH = canvasHeight + 2 * _canvasHitPadding;
    final double viewportW = constraints.maxWidth;
    final double viewportH = constraints.maxHeight;

    if (viewportW <= 0 || viewportH <= 0) return;

    // Scale so canvas fits comfortably inside viewport with a clean margin
    final double fitScale = math.min(viewportW / totalW, viewportH / totalH) * 0.92;
    final double initialScale = fitScale.clamp(0.2, 5.0);

    final double offsetX = (viewportW - totalW * initialScale) / 2;
    final double offsetY = (viewportH - totalH * initialScale) / 2;

    _transformController.value = Matrix4.translationValues(offsetX, offsetY, 0.0)
      ..multiply(Matrix4.diagonal3Values(initialScale, initialScale, 1.0));
    _currentScale = initialScale;
  }

  void _resetProgress() {
    if (_art == null || _progress == null) return;
    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Reset Progress?'),
        content: const Text('Are you sure you want to clear all colored pixels for this artwork?'),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(),
            child: const Text('Cancel'),
          ),
          TextButton(
            style: TextButton.styleFrom(foregroundColor: Colors.red),
            onPressed: () {
              Navigator.of(ctx).pop();
              _progressService.clearProgress(widget.artworkId);
              setState(() {
                _progress = ColoringProgress.empty(widget.artworkId, _art!.totalFillablePixels);
              });
            },
            child: const Text('Reset'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    if (_isLoading) {
      return const Scaffold(
        body: Center(child: CircularProgressIndicator()),
      );
    }

    if (_errorMessage != null || _art == null || _progress == null) {
      return Scaffold(
        appBar: AppBar(title: const Text('Error')),
        body: Center(
          child: Text(_errorMessage ?? 'Unknown error'),
        ),
      );
    }

    final remainingCounts = _calculateRemainingCounts();
    final canvasWidth = _art!.width * _basePixelSize;
    final canvasHeight = _art!.height * _basePixelSize;

    return Scaffold(
      backgroundColor: const Color(0xFFF8FAFC),
      appBar: AppBar(
        title: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              _art!.title,
              style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
            ),
            Text(
              '${_art!.category.toUpperCase()} • ${_art!.width}×${_art!.height}',
              style: TextStyle(fontSize: 11, color: Colors.grey.shade500, fontWeight: FontWeight.w500),
            ),
          ],
        ),
        elevation: 0,
        backgroundColor: Colors.white,
        foregroundColor: const Color(0xFF1E293B),
        bottom: PreferredSize(
          preferredSize: const Size.fromHeight(38),
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 6),
            child: ColoringProgressBar(
              progressFraction: _progress!.progressFraction,
              completedCount: _progress!.completedIndices.length,
              totalCount: _progress!.totalFillablePixels,
            ),
          ),
        ),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh_rounded),
            tooltip: 'Reset Progress',
            onPressed: _resetProgress,
          ),
        ],
      ),
      body: SafeArea(
        child: Column(
          children: [
            // Interactive Zoom & Pan Canvas Area
            Expanded(
              child: ClipRect(
                child: LayoutBuilder(
                  builder: (context, constraints) {
                    _initTransformIfNeeded(constraints, canvasWidth, canvasHeight);
                    return InteractiveViewer(
                      constrained: false,
                      transformationController: _transformController,
                      minScale: 0.2,
                      maxScale: 25.0,
                      boundaryMargin: const EdgeInsets.all(600),
                      child: Listener(
                        behavior: HitTestBehavior.opaque,
                        onPointerDown: _onPointerDown,
                        onPointerMove: _onPointerMove,
                        onPointerUp: _onPointerUp,
                        onPointerCancel: _onPointerCancel,
                        child: Padding(
                          padding: const EdgeInsets.all(_canvasHitPadding),
                          child: Container(
                            width: canvasWidth,
                            height: canvasHeight,
                            decoration: BoxDecoration(
                              color: Colors.white,
                              borderRadius: BorderRadius.circular(2),
                              boxShadow: [
                                BoxShadow(
                                  color: Colors.black.withValues(alpha: 0.10),
                                  blurRadius: 16,
                                  spreadRadius: 2,
                                  offset: const Offset(0, 4),
                                ),
                              ],
                            ),
                            child: CustomPaint(
                              size: Size(canvasWidth, canvasHeight),
                              painter: PixelPainter(
                                art: _art!,
                                completedIndices: _progress!.completedIndices,
                                selectedColorId: _selectedColorId,
                                pixelSize: _basePixelSize,
                                currentScale: _currentScale,
                              ),
                            ),
                          ),
                        ),
                      ),
                    );
                  },
                ),
              ),
            ),

            // Bottom color palette selector
            ColorPalette(
              palette: _art!.palette,
              selectedColorId: _selectedColorId,
              remainingCounts: remainingCounts,
              onColorSelected: (colorId) {
                setState(() {
                  _selectedColorId = colorId;
                });
              },
            ),
          ],
        ),
      ),
    );
  }
}
