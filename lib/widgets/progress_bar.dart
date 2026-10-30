import 'package:flutter/material.dart';

/// Clean animated top progress bar showing percentage and filled ratio.
class ColoringProgressBar extends StatelessWidget {
  final double progressFraction; // 0.0 to 1.0
  final int completedCount;
  final int totalCount;

  const ColoringProgressBar({
    super.key,
    required this.progressFraction,
    required this.completedCount,
    required this.totalCount,
  });

  @override
  Widget build(BuildContext context) {
    final int percent = (progressFraction * 100).round();

    return Column(
      mainAxisSize: MainAxisSize.min,
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Text(
              '$percent%',
              style: const TextStyle(
                fontWeight: FontWeight.bold,
                fontSize: 16,
                color: Color(0xFF1F2937),
              ),
            ),
            Text(
              '$completedCount / $totalCount pixels',
              style: TextStyle(
                fontSize: 12,
                color: Colors.grey.shade600,
                fontWeight: FontWeight.w500,
              ),
            ),
          ],
        ),
        const SizedBox(height: 6),
        ClipRRect(
          borderRadius: BorderRadius.circular(6),
          child: SizedBox(
            height: 8,
            child: TweenAnimationBuilder<double>(
              tween: Tween<double>(begin: 0.0, end: progressFraction.clamp(0.0, 1.0)),
              duration: const Duration(milliseconds: 200),
              curve: Curves.easeOutCubic,
              builder: (context, animatedValue, _) {
                return LinearProgressIndicator(
                  value: animatedValue,
                  backgroundColor: const Color(0xFFE5E7EB),
                  valueColor: const AlwaysStoppedAnimation<Color>(Color(0xFF10B981)),
                );
              },
            ),
          ),
        ),
      ],
    );
  }
}
