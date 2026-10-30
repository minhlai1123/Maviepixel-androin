import os
import json
import datetime
from typing import Dict, Any, List
from config import DATASET_DIR, ARTWORKS_DIR, PROJECT_ROOT

def update_pubspec_assets(artwork_ids: List[str]):
    """Automatically registers all artwork directories in pubspec.yaml assets section."""
    pubspec_path = os.path.join(PROJECT_ROOT, 'pubspec.yaml')
    if not os.path.exists(pubspec_path):
        return

    with open(pubspec_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Find the 'assets:' section
    in_assets = False
    assets_start_idx = -1
    assets_end_idx = -1

    for i, line in enumerate(lines):
        if line.strip().startswith('assets:'):
            in_assets = True
            assets_start_idx = i
            continue
        if in_assets:
            # An unindented line or a non-hyphen line ends assets
            if line.strip() and not line.startswith('    -') and not line.startswith('  #'):
                assets_end_idx = i
                break

    if assets_end_idx == -1 and in_assets:
        assets_end_idx = len(lines)

    if assets_start_idx != -1:
        # Generate new assets block
        new_asset_lines = ['  assets:\n', '    - assets/dataset/\n']
        for art_id in sorted(artwork_ids):
            new_asset_lines.append(f'    - assets/dataset/artworks/{art_id}/\n')

        # Replace lines in pubspec
        new_lines = lines[:assets_start_idx] + new_asset_lines + lines[assets_end_idx:]
        with open(pubspec_path, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        print(f"Updated pubspec.yaml with {len(artwork_ids)} artwork asset directories.")

def generate_catalog(dataset_dir: str = DATASET_DIR, sync_pubspec: bool = True) -> Dict[str, Any]:
    artworks_dir = os.path.join(dataset_dir, 'artworks')
    if not os.path.exists(artworks_dir):
        print(f"Artworks directory not found: {artworks_dir}")
        return {"total": 0, "artworks": []}

    catalog_artworks = []
    artwork_ids = []

    category_counts: Dict[str, int] = {}
    resolution_counts: Dict[str, int] = {}
    color_distribution: Dict[str, int] = {}

    production_count = 0
    benchmark_count = 0

    subdirs = sorted(os.listdir(artworks_dir))

    for item in subdirs:
        art_path = os.path.join(artworks_dir, item)
        if not os.path.isdir(art_path):
            continue

        meta_file = os.path.join(art_path, 'metadata.json')
        coloring_file = os.path.join(art_path, 'coloring.json')
        preview_file = os.path.join(art_path, 'preview.webp')

        if not (os.path.exists(coloring_file) and os.path.exists(preview_file)):
            continue

        meta_data = {}
        if os.path.exists(meta_file):
            try:
                with open(meta_file, 'r', encoding='utf-8') as f:
                    meta_data = json.load(f)
            except Exception:
                pass

        try:
            with open(coloring_file, 'r', encoding='utf-8') as f:
                color_data = json.load(f)
        except Exception:
            continue

        art_id = meta_data.get('id', color_data.get('id', item))
        title = meta_data.get('title', color_data.get('title', 'Untitled'))
        category = meta_data.get('category', color_data.get('category', 'general')).lower()
        width = meta_data.get('width', color_data.get('width', 64))
        height = meta_data.get('height', color_data.get('height', 64))
        color_count = meta_data.get('colorCount', len(color_data.get('palette', [])))

        # Check source type
        src_type = meta_data.get('source', {}).get('type', 'original')
        if src_type == 'benchmark':
            benchmark_count += 1
        else:
            production_count += 1

        catalog_entry = {
            "id": art_id,
            "title": title,
            "category": category,
            "width": width,
            "height": height,
            "colorCount": color_count,
            "preview": f"artworks/{art_id}/preview.webp",
            "data": f"artworks/{art_id}/coloring.json"
        }

        catalog_artworks.append(catalog_entry)
        artwork_ids.append(art_id)

        # Statistics
        category_counts[category] = category_counts.get(category, 0) + 1
        res_key = f"{width}x{height}"
        resolution_counts[res_key] = resolution_counts.get(res_key, 0) + 1

        if color_count <= 10:
            c_bucket = "8-10"
        elif color_count <= 16:
            c_bucket = "11-16"
        else:
            c_bucket = "17-24"
        color_distribution[c_bucket] = color_distribution.get(c_bucket, 0) + 1

    catalog = {
        "version": 1,
        "total": len(catalog_artworks),
        "artworks": catalog_artworks
    }

    # Save catalog.json
    catalog_path = os.path.join(dataset_dir, 'catalog.json')
    with open(catalog_path, 'w', encoding='utf-8') as f:
        json.dump(catalog, f, indent=2)

    # Save dataset_manifest.json
    manifest = {
        "datasetVersion": 1,
        "pipelineVersion": "1.0.0",
        "generatedAt": datetime.datetime.now().isoformat(),
        "totalArtworks": len(catalog_artworks),
        "productionArtworks": production_count,
        "benchmarkArtworks": benchmark_count,
        "categoryCounts": category_counts,
        "resolutionDistribution": resolution_counts,
        "colorDistribution": color_distribution
    }
    manifest_path = os.path.join(dataset_dir, 'dataset_manifest.json')
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)

    print(f"Generated catalog.json with {len(catalog_artworks)} artworks.")
    print(f"Generated dataset_manifest.json (Production: {production_count}, Benchmark: {benchmark_count})")

    # Update pubspec.yaml assets if requested
    if sync_pubspec:
        update_pubspec_assets(artwork_ids)

    return catalog

if __name__ == '__main__':
    generate_catalog()
