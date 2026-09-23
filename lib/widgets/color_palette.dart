import 'package:flutter/material.dart';
import '../models/palette_color.dart';

/// Horizontal scrollable color palette bar for Color by Number.
/// Shows color swatch, number ID, remaining pixel count, and completion checkmark.
class ColorPalette extends StatelessWidget {
  final List<PaletteColor> palette;
  final int selectedColorId;
  final Map<int, int> remainingCounts; // colorId -> count of uncolored pixels
  final ValueChanged<int> onColorSelected;

  const ColorPalette({
    super.key,
    required this.palette,
    required this.selectedColorId,
    required this.remainingCounts,
    required this.onColorSelected,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      height: 76,
      padding: const EdgeInsets.symmetric(vertical: 8, horizontal: 8),
      decoration: BoxDecoration(
        color: Colors.white,
        boxShadow: [
          BoxShadow(
            color: Colors.black.withValues(alpha: 0.06),
            offset: const Offset(0, -2),
            blurRadius: 8,
          ),
        ],
      ),
      child: ListView.separated(
        physics: const BouncingScrollPhysics(),
        scrollDirection: Axis.horizontal,
        itemCount: palette.length,
        separatorBuilder: (_, _) => const SizedBox(width: 8),
        itemBuilder: (context, index) {
          final colorItem = palette[index];
          final colorId = colorItem.id;
          final isSelected = (colorId == selectedColorId);
          final remaining = remainingCounts[colorId] ?? 0;
          final isDone = remaining == 0;

          // Determine contrasting text color for inside the swatch
          final lum = colorItem.color.computeLuminance();
          final textOnColor = lum > 0.55 ? Colors.black87 : Colors.white;

          final label = isDone
              ? 'Color $colorId, completed'
              : 'Color $colorId, $remaining uncolored pixels';

          return Semantics(
            button: true,
            selected: isSelected,
            label: label,
            child: Tooltip(
              message: isDone ? 'Color $colorId (Done)' : 'Color $colorId ($remaining left)',
              child: GestureDetector(
                onTap: () => onColorSelected(colorId),
                child: AnimatedContainer(
                  duration: const Duration(milliseconds: 150),
                  width: isSelected ? 56 : 48,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    border: Border.all(
                      color: isSelected ? const Color(0xFF2563EB) : Colors.grey.shade300,
                      width: isSelected ? 3.0 : 1.5,
                    ),
                boxShadow: isSelected
                    ? [
                        BoxShadow(
                          color: const Color(0xFF2563EB).withValues(alpha: 0.3),
                          blurRadius: 8,
                          spreadRadius: 2,
                        )
                      ]
                    : null,
              ),
              child: Stack(
                alignment: Alignment.center,
                children: [
                  // Color fill circle
                  Container(
                    width: isSelected ? 50 : 42,
                    height: isSelected ? 50 : 42,
                    decoration: BoxDecoration(
                      color: colorItem.color,
                      shape: BoxShape.circle,
                    ),
                    alignment: Alignment.center,
                    child: isDone
                        ? Icon(
                            Icons.check_rounded,
                            color: textOnColor,
                            size: isSelected ? 22 : 18,
                          )
                        : Text(
                            '$colorId',
                            style: TextStyle(
                              color: textOnColor,
                              fontWeight: FontWeight.bold,
                              fontSize: isSelected ? 15 : 13,
                            ),
                          ),
                  ),

                  // Remaining count badge
                  if (!isDone && remaining > 0)
                    Positioned(
                      top: 0,
                      right: 0,
                      child: Container(
                        padding: const EdgeInsets.symmetric(horizontal: 4, vertical: 1),
                        decoration: BoxDecoration(
                          color: Colors.black87,
                          borderRadius: BorderRadius.circular(8),
                        ),
                        child: Text(
                          '$remaining',
                          style: const TextStyle(
                            color: Colors.white,
                            fontSize: 9,
                            fontWeight: FontWeight.w600,
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ),
          ),
          ),
          );
        },
      ),
    );
  }
}
