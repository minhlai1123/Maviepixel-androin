import 'package:flutter/material.dart';
import '../models/catalog_entry.dart';
import '../services/artwork_service.dart';
import '../services/local_progress_service.dart';
import '../widgets/artwork_card.dart';
import 'coloring_screen.dart';

/// Main Gallery screen with virtualized grid loading and category filtering.
/// Designed to scale effortlessly to 500 and 1,000+ artworks.
class GalleryScreen extends StatefulWidget {
  const GalleryScreen({super.key});

  @override
  State<GalleryScreen> createState() => _GalleryScreenState();
}

class _GalleryScreenState extends State<GalleryScreen> {
  final LocalProgressService _progressService = LocalProgressService();
  final TextEditingController _searchController = TextEditingController();

  List<CatalogEntry> _allArtworks = [];
  Map<String, double> _progressMap = {};
  String _selectedCategory = 'All';
  String _searchQuery = '';
  bool _isLoading = true;
  String? _errorMessage;

  static const List<String> _categories = [
    'All',
    'animals',
    'nature',
    'flowers',
    'vehicles',
    'food',
    'buildings',
    'sports',
    'objects',
    'fantasy',
    'cute',
  ];

  @override
  void initState() {
    super.initState();
    _loadCatalogAndProgress();
  }

  @override
  void dispose() {
    _searchController.dispose();
    super.dispose();
  }

  Future<void> _loadCatalogAndProgress() async {
    try {
      final catalog = await ArtworkService.loadCatalog();
      final progressMap = await _progressService.getAllProgressSummaries();

      if (mounted) {
        setState(() {
          _allArtworks = catalog;
          _progressMap = progressMap;
          _isLoading = false;
        });
      }
    } catch (e) {
      if (mounted) {
        setState(() {
          _errorMessage = 'Could not load catalog: $e';
          _isLoading = false;
        });
      }
    }
  }

  Future<void> _refreshProgress() async {
    final progressMap = await _progressService.getAllProgressSummaries();
    if (mounted) {
      setState(() {
        _progressMap = progressMap;
      });
    }
  }

  List<CatalogEntry> get _filteredArtworks {
    return _allArtworks.where((art) {
      final matchesCategory = _selectedCategory == 'All' ||
          art.category.toLowerCase() == _selectedCategory.toLowerCase();
      final matchesSearch = _searchQuery.isEmpty ||
          art.title.toLowerCase().contains(_searchQuery.toLowerCase()) ||
          art.id.toLowerCase().contains(_searchQuery.toLowerCase());
      return matchesCategory && matchesSearch;
    }).toList();
  }

  void _openArtwork(CatalogEntry artwork) async {
    await Navigator.of(context).push(
      MaterialPageRoute(
        builder: (context) => ColoringScreen(
          dataAssetPath: artwork.fullDataAssetPath,
          artworkId: artwork.id,
        ),
      ),
    );
    // Refresh progress when returning
    _refreshProgress();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF8FAFC),
      appBar: AppBar(
        title: Row(
          children: [
            Container(
              padding: const EdgeInsets.all(6),
              decoration: BoxDecoration(
                color: const Color(0xFF2563EB),
                borderRadius: BorderRadius.circular(8),
              ),
              child: const Icon(Icons.palette_rounded, color: Colors.white, size: 20),
            ),
            const SizedBox(width: 10),
            const Text(
              'MAVIE',
              style: TextStyle(fontWeight: FontWeight.w900, letterSpacing: 1.2),
            ),
          ],
        ),
        elevation: 0,
        backgroundColor: Colors.white,
        foregroundColor: const Color(0xFF1E293B),
      ),
      body: SafeArea(
        child: Column(
          children: [
            // Search field
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
              child: TextField(
                controller: _searchController,
                onChanged: (value) => setState(() => _searchQuery = value.trim()),
                decoration: InputDecoration(
                  hintText: 'Search artworks...',
                  prefixIcon: const Icon(Icons.search_rounded, size: 20),
                  suffixIcon: _searchQuery.isNotEmpty
                      ? IconButton(
                          icon: const Icon(Icons.clear_rounded, size: 18),
                          tooltip: 'Clear search',
                          onPressed: () {
                            _searchController.clear();
                            setState(() => _searchQuery = '');
                          },
                        )
                      : null,
                  filled: true,
                  fillColor: Colors.white,
                  contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                  border: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(12),
                    borderSide: BorderSide(color: Colors.grey.shade300),
                  ),
                  enabledBorder: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(12),
                    borderSide: BorderSide(color: Colors.grey.shade200),
                  ),
                ),
              ),
            ),

            // Category filter chips
            SizedBox(
              height: 42,
              child: ListView.separated(
                physics: const BouncingScrollPhysics(),
                padding: const EdgeInsets.symmetric(horizontal: 16),
                scrollDirection: Axis.horizontal,
                itemCount: _categories.length,
                separatorBuilder: (_, _) => const SizedBox(width: 8),
                itemBuilder: (context, index) {
                  final cat = _categories[index];
                  final isSelected = (_selectedCategory == cat);

                  return ChoiceChip(
                    showCheckmark: false,
                    label: Text(
                      cat.toUpperCase(),
                      style: TextStyle(
                        fontSize: 11,
                        fontWeight: FontWeight.bold,
                        color: isSelected ? Colors.white : Colors.grey.shade700,
                      ),
                    ),
                    selected: isSelected,
                    selectedColor: const Color(0xFF2563EB),
                    backgroundColor: Colors.white,
                    side: BorderSide(
                      color: isSelected ? const Color(0xFF2563EB) : Colors.grey.shade300,
                    ),
                    onSelected: (selected) {
                      if (selected) {
                        setState(() => _selectedCategory = cat);
                      }
                    },
                  );
                },
              ),
            ),

            // Artwork count & filter label row
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 8, 16, 4),
              child: Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Text(
                    _selectedCategory == 'All'
                        ? 'All Artworks'
                        : '${_selectedCategory[0].toUpperCase()}${_selectedCategory.substring(1)}',
                    style: const TextStyle(
                      fontWeight: FontWeight.bold,
                      fontSize: 13,
                      color: Color(0xFF334155),
                    ),
                  ),
                  Text(
                    '${_filteredArtworks.length} artworks',
                    style: TextStyle(
                      fontSize: 12,
                      color: Colors.grey.shade500,
                      fontWeight: FontWeight.w500,
                    ),
                  ),
                ],
              ),
            ),

            // Artwork Grid
            Expanded(
              child: _buildGridContent(),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildGridContent() {
    if (_isLoading) {
      return const Center(child: CircularProgressIndicator());
    }

    if (_errorMessage != null) {
      return Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text(_errorMessage!, style: const TextStyle(color: Colors.red)),
            const SizedBox(height: 12),
            ElevatedButton(
              onPressed: _loadCatalogAndProgress,
              child: const Text('Retry'),
            ),
          ],
        ),
      );
    }

    final artworks = _filteredArtworks;

    if (artworks.isEmpty) {
      return Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(Icons.image_not_supported_outlined, size: 48, color: Colors.grey.shade400),
            const SizedBox(height: 12),
            Text(
              'No artworks found',
              style: TextStyle(color: Colors.grey.shade600, fontSize: 16),
            ),
            if (_searchQuery.isNotEmpty || _selectedCategory != 'All') ...[
              const SizedBox(height: 12),
              OutlinedButton.icon(
                icon: const Icon(Icons.refresh_rounded, size: 16),
                label: const Text('Reset Filters'),
                onPressed: () {
                  _searchController.clear();
                  setState(() {
                    _searchQuery = '';
                    _selectedCategory = 'All';
                  });
                },
              ),
            ],
          ],
        ),
      );
    }

    final screenWidth = MediaQuery.of(context).size.width;
    final int crossAxisCount = screenWidth >= 900 ? 4 : (screenWidth >= 600 ? 3 : 2);

    return RefreshIndicator(
      onRefresh: _loadCatalogAndProgress,
      child: GridView.builder(
        physics: const BouncingScrollPhysics(parent: AlwaysScrollableScrollPhysics()),
        padding: const EdgeInsets.all(12),
        gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
          crossAxisCount: crossAxisCount,
          childAspectRatio: 0.82,
          crossAxisSpacing: 12,
          mainAxisSpacing: 12,
        ),
        itemCount: artworks.length,
        itemBuilder: (context, index) {
          final art = artworks[index];
          final progressFraction = _progressMap[art.id] ?? 0.0;
          return ArtworkCard(
            artwork: art,
            progressFraction: progressFraction,
            onTap: () => _openArtwork(art),
          );
        },
      ),
    );
  }
}
