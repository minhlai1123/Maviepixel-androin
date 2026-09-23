/// Lightweight representation of an artwork in catalog.json.
/// Does not load pixel matrix to keep memory minimal.
class CatalogEntry {
  final String id;
  final String title;
  final String category;
  final int width;
  final int height;
  final int colorCount;
  final String preview;
  final String data;

  const CatalogEntry({
    required this.id,
    required this.title,
    required this.category,
    required this.width,
    required this.height,
    required this.colorCount,
    required this.preview,
    required this.data,
  });

  factory CatalogEntry.fromJson(Map<String, dynamic> json) {
    return CatalogEntry(
      id: json['id'] as String,
      title: json['title'] as String? ?? 'Untitled',
      category: json['category'] as String? ?? 'general',
      width: json['width'] as int? ?? 64,
      height: json['height'] as int? ?? 64,
      colorCount: json['colorCount'] as int? ?? 16,
      preview: json['preview'] as String? ?? '',
      data: json['data'] as String? ?? '',
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'title': title,
        'category': category,
        'width': width,
        'height': height,
        'colorCount': colorCount,
        'preview': preview,
        'data': data,
      };

  /// Full asset path for preview image
  String get fullPreviewAssetPath {
    if (preview.startsWith('assets/')) return preview;
    return 'assets/dataset/$preview';
  }

  /// Full asset path for coloring JSON
  String get fullDataAssetPath {
    if (data.startsWith('assets/')) return data;
    return 'assets/dataset/$data';
  }
}
