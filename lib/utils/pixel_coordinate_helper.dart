import 'package:flutter/material.dart';

/// Represents a validated (row, col) grid coordinate in the pixel art canvas.
class PixelCoordinate {
  final int row;
  final int col;

  const PixelCoordinate({required this.row, required this.col});

  int toIndex(int width) => row * width + col;

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is PixelCoordinate &&
          runtimeType == other.runtimeType &&
          row == other.row &&
          col == other.col;

  @override
  int get hashCode => row.hashCode ^ col.hashCode;

  @override
  String toString() => 'PixelCoordinate(row: $row, col: $col)';
}

/// Helper for coordinate transformations between screen space, canvas space, and grid space.
/// Ensures that zoom, pan, and offset do not cause pixel drift or off-by-one errors.
class PixelCoordinateHelper {
  /// Converts a screen/viewport local tap position to the untransformed canvas scene position,
  /// using the TransformationController's matrix.
  static Offset screenToCanvas(Offset screenOffset, Matrix4 transformMatrix) {
    // Inverse transformation: sceneOffset = Matrix^-1 * screenOffset
    final Matrix4 inverse = Matrix4.inverted(transformMatrix);
    return MatrixUtils.transformPoint(inverse, screenOffset);
  }

  /// Converts a canvas scene offset into a grid (row, col) coordinate.
  /// Returns null if the tap falls outside the bounds [0, gridWidth * pixelSize] or [0, gridHeight * pixelSize].
  static PixelCoordinate? canvasToGrid({
    required Offset canvasOffset,
    required double pixelSize,
    required int gridWidth,
    required int gridHeight,
  }) {
    if (pixelSize <= 0) return null;

    final double totalWidth = gridWidth * pixelSize;
    final double totalHeight = gridHeight * pixelSize;

    if (canvasOffset.dx < 0 ||
        canvasOffset.dx >= totalWidth ||
        canvasOffset.dy < 0 ||
        canvasOffset.dy >= totalHeight) {
      return null;
    }

    final int col = (canvasOffset.dx / pixelSize).floor();
    final int row = (canvasOffset.dy / pixelSize).floor();

    if (col < 0 || col >= gridWidth || row < 0 || row >= gridHeight) {
      return null;
    }

    return PixelCoordinate(row: row, col: col);
  }

  /// Direct end-to-end conversion from screen tap position to grid (row, col).
  /// Returns null if out-of-bounds.
  static PixelCoordinate? screenToGrid({
    required Offset screenOffset,
    required Matrix4 transformMatrix,
    required double pixelSize,
    required int gridWidth,
    required int gridHeight,
  }) {
    final Offset canvasOffset = screenToCanvas(screenOffset, transformMatrix);
    return canvasToGrid(
      canvasOffset: canvasOffset,
      pixelSize: pixelSize,
      gridWidth: gridWidth,
      gridHeight: gridHeight,
    );
  }

  /// Calculates top-left offset of a pixel in canvas coordinates
  static Offset pixelTopLeft(int row, int col, double pixelSize) {
    return Offset(col * pixelSize, row * pixelSize);
  }

  /// Calculates center offset of a pixel in canvas coordinates
  static Offset pixelCenter(int row, int col, double pixelSize) {
    return Offset((col + 0.5) * pixelSize, (row + 0.5) * pixelSize);
  }
}
