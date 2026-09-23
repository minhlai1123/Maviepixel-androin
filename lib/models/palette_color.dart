import 'package:flutter/material.dart';

/// Represents a single color entry in an artwork's palette.
class PaletteColor {
  final int id;
  final String hex;
  final Color color;

  const PaletteColor({
    required this.id,
    required this.hex,
    required this.color,
  });

  /// Parse hex color string (e.g. "#F5D6A1" or "F5D6A1") to Color.
  factory PaletteColor.fromJson(Map<String, dynamic> json) {
    final id = json['id'] as int;
    final hexStr = json['color'] as String;
    return PaletteColor(
      id: id,
      hex: hexStr,
      color: _parseHexColor(hexStr),
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'color': hex,
      };

  static Color _parseHexColor(String hexString) {
    String cleanHex = hexString.replaceAll('#', '').trim();
    if (cleanHex.length == 6) {
      cleanHex = 'FF$cleanHex';
    }
    final intColor = int.tryParse(cleanHex, radix: 16) ?? 0xFF000000;
    return Color(intColor);
  }

  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      other is PaletteColor && runtimeType == other.runtimeType && id == other.id && hex == other.hex;

  @override
  int get hashCode => id.hashCode ^ hex.hashCode;
}
