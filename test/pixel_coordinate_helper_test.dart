import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mavie/utils/pixel_coordinate_helper.dart';

void main() {
  group('PixelCoordinateHelper Tests', () {
    const double pixelSize = 10.0;
    const int gridWidth = 64;
    const int gridHeight = 64;

    test('1x scale (identity matrix): exact coordinate mapping', () {
      final matrix = Matrix4.identity();

      // Top-left pixel (0, 0)
      var coord = PixelCoordinateHelper.screenToGrid(
        screenOffset: const Offset(5.0, 5.0),
        transformMatrix: matrix,
        pixelSize: pixelSize,
        gridWidth: gridWidth,
        gridHeight: gridHeight,
      );
      expect(coord, equals(const PixelCoordinate(row: 0, col: 0)));

      // Pixel (10, 20): row 10 (y = 105), col 20 (x = 205)
      coord = PixelCoordinateHelper.screenToGrid(
        screenOffset: const Offset(205.0, 105.0),
        transformMatrix: matrix,
        pixelSize: pixelSize,
        gridWidth: gridWidth,
        gridHeight: gridHeight,
      );
      expect(coord, equals(const PixelCoordinate(row: 10, col: 20)));

      // Bottom-right pixel (63, 63): x = 639.9, y = 639.9
      coord = PixelCoordinateHelper.screenToGrid(
        screenOffset: const Offset(639.9, 639.9),
        transformMatrix: matrix,
        pixelSize: pixelSize,
        gridWidth: gridWidth,
        gridHeight: gridHeight,
      );
      expect(coord, equals(const PixelCoordinate(row: 63, col: 63)));
    });

    test('2.5x zoom with pan offset: exact hit-testing', () {
      const double scale = 2.5;
      const double panX = -100.0;
      const double panY = -150.0;

      final matrix = Matrix4.translationValues(panX, panY, 0.0)
        ..multiply(Matrix4.diagonal3Values(scale, scale, 1.0));

      // Target canvas point: row 15, col 25 -> canvas point (255.0, 155.0)
      // Screen point = scale * canvas + pan
      final double screenX = 255.0 * scale + panX; // 255 * 2.5 - 100 = 537.5
      final double screenY = 155.0 * scale + panY; // 155 * 2.5 - 150 = 237.5

      final coord = PixelCoordinateHelper.screenToGrid(
        screenOffset: Offset(screenX, screenY),
        transformMatrix: matrix,
        pixelSize: pixelSize,
        gridWidth: gridWidth,
        gridHeight: gridHeight,
      );

      expect(coord, equals(const PixelCoordinate(row: 15, col: 25)));
    });

    test('5.0x zoom with extreme pan: exact hit-testing', () {
      const double scale = 5.0;
      const double panX = -800.0;
      const double panY = -600.0;

      final matrix = Matrix4.translationValues(panX, panY, 0.0)
        ..multiply(Matrix4.diagonal3Values(scale, scale, 1.0));

      // Target canvas: row 30 (y=305), col 40 (x=405)
      final double screenX = 405.0 * scale + panX;
      final double screenY = 305.0 * scale + panY;

      final coord = PixelCoordinateHelper.screenToGrid(
        screenOffset: Offset(screenX, screenY),
        transformMatrix: matrix,
        pixelSize: pixelSize,
        gridWidth: gridWidth,
        gridHeight: gridHeight,
      );

      expect(coord, equals(const PixelCoordinate(row: 30, col: 40)));
    });

    test('Out-of-bounds hits return null and never trigger neighboring pixel', () {
      final matrix = Matrix4.identity();

      // Negative coordinates
      expect(
        PixelCoordinateHelper.screenToGrid(
          screenOffset: const Offset(-0.1, 50.0),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: gridWidth,
          gridHeight: gridHeight,
        ),
        isNull,
      );

      expect(
        PixelCoordinateHelper.screenToGrid(
          screenOffset: const Offset(50.0, -1.0),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: gridWidth,
          gridHeight: gridHeight,
        ),
        isNull,
      );

      // Beyond grid width (640.0 is boundary)
      expect(
        PixelCoordinateHelper.screenToGrid(
          screenOffset: const Offset(640.0, 100.0),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: gridWidth,
          gridHeight: gridHeight,
        ),
        isNull,
      );

      // Beyond grid height
      expect(
        PixelCoordinateHelper.screenToGrid(
          screenOffset: const Offset(100.0, 640.1),
          transformMatrix: matrix,
          pixelSize: pixelSize,
          gridWidth: gridWidth,
          gridHeight: gridHeight,
        ),
        isNull,
      );
    });
  });
}
