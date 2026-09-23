import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mavie/utils/pixel_coordinate_helper.dart';

void main() {
  group('Comprehensive Zoom + Pan + Hit Testing QA Suite', () {
    const double pixelSize = 12.0;

    // Test across all 4 supported resolutions
    for (final res in [32, 64, 128, 256]) {
      group('Resolution ${res}x$res Tests', () {
        final double gridWidthPx = res * pixelSize;
        final double gridHeightPx = res * pixelSize;

        test('Zoom levels [0.4x, 1x, 2.5x, 5x, 10x, 25x] at identity pan', () {
          for (final zoom in [0.4, 1.0, 2.5, 5.0, 10.0, 25.0]) {
            final matrix = Matrix4.diagonal3Values(zoom, zoom, 1.0);

            // Test Center pixel
            final centerRow = res ~/ 2;
            final centerCol = res ~/ 2;
            final centerCanvasOffset = PixelCoordinateHelper.pixelCenter(centerRow, centerCol, pixelSize);
            final centerScreenOffset = Offset(centerCanvasOffset.dx * zoom, centerCanvasOffset.dy * zoom);

            final hitCenter = PixelCoordinateHelper.screenToGrid(
              screenOffset: centerScreenOffset,
              transformMatrix: matrix,
              pixelSize: pixelSize,
              gridWidth: res,
              gridHeight: res,
            );
            expect(hitCenter, equals(PixelCoordinate(row: centerRow, col: centerCol)),
                reason: 'Failed center hit at zoom $zoom for resolution $res');

            // Test Corner pixel (0, 0)
            final cornerOffset = PixelCoordinateHelper.pixelCenter(0, 0, pixelSize);
            final hitCorner = PixelCoordinateHelper.screenToGrid(
              screenOffset: Offset(cornerOffset.dx * zoom, cornerOffset.dy * zoom),
              transformMatrix: matrix,
              pixelSize: pixelSize,
              gridWidth: res,
              gridHeight: res,
            );
            expect(hitCorner, equals(const PixelCoordinate(row: 0, col: 0)),
                reason: 'Failed top-left corner hit at zoom $zoom for resolution $res');

            // Test Bottom-Right Corner (res-1, res-1)
            final brOffset = PixelCoordinateHelper.pixelCenter(res - 1, res - 1, pixelSize);
            final hitBr = PixelCoordinateHelper.screenToGrid(
              screenOffset: Offset(brOffset.dx * zoom, brOffset.dy * zoom),
              transformMatrix: matrix,
              pixelSize: pixelSize,
              gridWidth: res,
              gridHeight: res,
            );
            expect(hitBr, equals(PixelCoordinate(row: res - 1, col: res - 1)),
                reason: 'Failed bottom-right corner hit at zoom $zoom for resolution $res');
          }
        });

        test('Pan in 8 directions with 2.5x zoom', () {
          const double zoom = 2.5;
          final panDirections = {
            'left': const Offset(-80.0, 0.0),
            'right': const Offset(80.0, 0.0),
            'up': const Offset(0.0, -80.0),
            'down': const Offset(0.0, 80.0),
            'top-left': const Offset(-120.0, -120.0),
            'top-right': const Offset(120.0, -120.0),
            'bottom-left': const Offset(-120.0, 120.0),
            'bottom-right': const Offset(120.0, 120.0),
          };

          for (final entry in panDirections.entries) {
            final panName = entry.key;
            final pan = entry.value;

            final matrix = Matrix4.translationValues(pan.dx, pan.dy, 0.0)
              ..multiply(Matrix4.diagonal3Values(zoom, zoom, 1.0));

            // Select a safe test pixel inside the grid
            const int targetRow = 10;
            const int targetCol = 15;
            final canvasOffset = PixelCoordinateHelper.pixelCenter(targetRow, targetCol, pixelSize);
            final screenOffset = Offset(
              canvasOffset.dx * zoom + pan.dx,
              canvasOffset.dy * zoom + pan.dy,
            );

            final hit = PixelCoordinateHelper.screenToGrid(
              screenOffset: screenOffset,
              transformMatrix: matrix,
              pixelSize: pixelSize,
              gridWidth: res,
              gridHeight: res,
            );

            expect(hit, equals(const PixelCoordinate(row: targetRow, col: targetCol)),
                reason: 'Pan $panName hit mismatch for resolution $res');
          }
        });

        test('Boundary and near-boundary precision hit testing', () {
          final matrix = Matrix4.identity();

          // 0.1px inside top-left -> (0, 0)
          var hit = PixelCoordinateHelper.screenToGrid(
            screenOffset: const Offset(0.1, 0.1),
            transformMatrix: matrix,
            pixelSize: pixelSize,
            gridWidth: res,
            gridHeight: res,
          );
          expect(hit, equals(const PixelCoordinate(row: 0, col: 0)));

          // 0.1px outside top-left -> null (no neighbor hit)
          hit = PixelCoordinateHelper.screenToGrid(
            screenOffset: const Offset(-0.1, 5.0),
            transformMatrix: matrix,
            pixelSize: pixelSize,
            gridWidth: res,
            gridHeight: res,
          );
          expect(hit, isNull);

          hit = PixelCoordinateHelper.screenToGrid(
            screenOffset: const Offset(5.0, -0.1),
            transformMatrix: matrix,
            pixelSize: pixelSize,
            gridWidth: res,
            gridHeight: res,
          );
          expect(hit, isNull);

          // 0.1px inside bottom-right boundary -> (res-1, res-1)
          hit = PixelCoordinateHelper.screenToGrid(
            screenOffset: Offset(gridWidthPx - 0.1, gridHeightPx - 0.1),
            transformMatrix: matrix,
            pixelSize: pixelSize,
            gridWidth: res,
            gridHeight: res,
          );
          expect(hit, equals(PixelCoordinate(row: res - 1, col: res - 1)));

          // Exactly on or beyond boundary -> null
          hit = PixelCoordinateHelper.screenToGrid(
            screenOffset: Offset(gridWidthPx, gridHeightPx / 2),
            transformMatrix: matrix,
            pixelSize: pixelSize,
            gridWidth: res,
            gridHeight: res,
          );
          expect(hit, isNull);

          hit = PixelCoordinateHelper.screenToGrid(
            screenOffset: Offset(gridWidthPx / 2, gridHeightPx + 0.1),
            transformMatrix: matrix,
            pixelSize: pixelSize,
            gridWidth: res,
            gridHeight: res,
          );
          expect(hit, isNull);
        });

        test('Pixel boundary adjacency test: never cross into neighboring pixel', () {
          final matrix = Matrix4.identity();

          // Between row 5 and row 6 (boundary at 6 * 12.0 = 72.0)
          // 71.99 is row 5
          var hit = PixelCoordinateHelper.screenToGrid(
            screenOffset: const Offset(50.0, 71.99),
            transformMatrix: matrix,
            pixelSize: pixelSize,
            gridWidth: res,
            gridHeight: res,
          );
          expect(hit?.row, equals(5));

          // 72.01 is row 6
          hit = PixelCoordinateHelper.screenToGrid(
            screenOffset: const Offset(50.0, 72.01),
            transformMatrix: matrix,
            pixelSize: pixelSize,
            gridWidth: res,
            gridHeight: res,
          );
          expect(hit?.row, equals(6));
        });
      });
    }
  });
}
