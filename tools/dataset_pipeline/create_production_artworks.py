"""
MAVIE Production Artworks Generator (Phase 3.3: 500 Artworks).

Generates exactly 500 production-grade 64x64 pixel art master PNGs and .meta.json files
across 10 categories (50 artworks each):
- animals (prod_animals_0001 to 0050)
- nature (prod_nature_0001 to 0050)
- flowers (prod_flowers_0001 to 0050)
- vehicles (prod_vehicles_0001 to 0050)
- food (prod_food_0001 to 0050)
- buildings (prod_buildings_0001 to 0050)
- sports (prod_sports_0001 to 0050)
- fantasy (prod_fantasy_0001 to 0050)
- cute (prod_cute_0001 to 0050)
- objects (prod_objects_0001 to 0050)

All 500 master artworks are Original Works created for MAVIE under CC0 1.0 Universal.
"""

import os
import sys
import json
import numpy as np
from PIL import Image

# Add current directory to sys.path so relative/direct imports work
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from artworks_generator import ALL_ARTWORKS
from artworks_generator.common import create_meta


def build_all(output_base: str = "input/production"):
    os.makedirs(output_base, exist_ok=True)
    total_artworks = len(ALL_ARTWORKS)
    print(f"Generating {total_artworks} production master artworks into '{output_base}'...")

    category_counts = {}
    stats = []

    for art_id, title, category, draw_fn in ALL_ARTWORKS:
        cat_dir = os.path.join(output_base, category)
        os.makedirs(cat_dir, exist_ok=True)

        png_path = os.path.join(cat_dir, f"{art_id}.png")
        meta_path = os.path.join(cat_dir, f"{art_id}.meta.json")

        # 1. Render pixel matrix
        arr = draw_fn()
        assert arr.shape == (64, 64, 4), f"Artwork {art_id} must be 64x64 RGBA, got {arr.shape}"

        img = Image.fromarray(arr, mode='RGBA')
        img.save(png_path, 'PNG')

        # 2. Render metadata
        meta = create_meta(title, category)
        with open(meta_path, 'w', encoding='utf-8') as f:
            json.dump(meta, f, indent=2)

        # 3. Analyze colors
        opaque = arr[arr[:, :, 3] >= 128][:, :3]
        unique_colors = len(set(tuple(p) for p in opaque))
        category_counts[category] = category_counts.get(category, 0) + 1

        stats.append((art_id, title, category, unique_colors))

    print("\n--- Production Artworks Generation Summary ---")
    print(f"Total Master Artworks Generated: {len(stats)}")
    print("Categories:")
    for cat, count in sorted(category_counts.items()):
        print(f"  - {cat}: {count} artworks")
    
    color_counts = [s[3] for s in stats]
    print(f"Color range: min {min(color_counts)}, max {max(color_counts)}, avg {sum(color_counts)/len(color_counts):.1f}")
    print(f"All {len(stats)} artworks written successfully to {output_base}/.")


if __name__ == '__main__':
    build_all()
