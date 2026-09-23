import os
import sys
import json
import argparse
import random
from typing import List, Dict, Tuple
import numpy as np
from PIL import Image

from config import (
    CATEGORIES, SUPPORTED_RESOLUTIONS, DEFAULT_RESOLUTION,
    DATASET_DIR, ARTWORKS_DIR
)
from generate_catalog import generate_catalog

def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02X}{g:02X}{b:02X}"

# Curated harmonious color palettes for each category
CATEGORY_PALETTES = {
    'animals': [
        "#1F1F1F", "#F3A683", "#E77F67", "#786FA6", "#F8A5C2",
        "#63CDDA", "#EA8685", "#596275", "#F7D794", "#303952",
        "#E15F41", "#C44569", "#778BEB", "#546DE5", "#F5CD79"
    ],
    'nature': [
        "#130F40", "#2ED573", "#10AC84", "#1DD1A1", "#1B9CFC",
        "#FEEAA7", "#55E6C1", "#58B19F", "#25CCF7", "#D63031",
        "#009432", "#006266", "#A3CB38", "#1289A7", "#12CBC4"
    ],
    'flowers': [
        "#2C3E50", "#E84393", "#FD79A8", "#FF7675", "#FAB1A0",
        "#FFEAA7", "#00B894", "#55E6C1", "#FDA7DF", "#D980FA",
        "#B53471", "#833471", "#ED4C67", "#F368E0", "#FF9FF3"
    ],
    'vehicles': [
        "#1E272E", "#0984E3", "#74B9FF", "#D63031", "#FF7675",
        "#F39C12", "#E67E22", "#2C3E50", "#BDC3C7", "#7F8C8D",
        "#27AE60", "#2980B9", "#8E44AD", "#34495E", "#E74C3C"
    ],
    'food': [
        "#2C1810", "#FF4757", "#FFA502", "#2ED573", "#1E90FF",
        "#FF6B81", "#70A1FF", "#ECCC68", "#FF7F50", "#A4B0BE",
        "#EE5253", "#FF9F43", "#10AC84", "#F368E0", "#0ABDE3"
    ],
    'buildings': [
        "#2D3436", "#636E72", "#B2BEC3", "#DFE6E9", "#0984E3",
        "#74B9FF", "#F1C40F", "#E67E22", "#E74C3C", "#34495E",
        "#1ABC9C", "#9B59B6", "#95A5A6", "#D35400", "#C0392B"
    ],
    'sports': [
        "#182C61", "#FC427B", "#E84118", "#00A8FF", "#4CD137",
        "#FBC531", "#487EB0", "#44BD32", "#8C7AE6", "#273C75",
        "#3B3B98", "#FEA47F", "#25CCF7", "#E71C23", "#1B9CFC"
    ],
    'objects': [
        "#2C3A47", "#F8EFBA", "#58B19F", "#25CCF7", "#FD7272",
        "#54A0FF", "#00D2D3", "#1DD1A1", "#FF9F43", "#EE5253",
        "#3B3B98", "#182C61", "#0ABDE3", "#10AC84", "#FF6B6B"
    ],
    'fantasy': [
        "#130F40", "#6D214F", "#B33771", "#3B3B98", "#182C61",
        "#BDC581", "#E056FD", "#686DE0", "#30336B", "#95AFC0",
        "#82589F", "#4834D4", "#BE2EDD", "#22A6B3", "#F0932B"
    ],
    'cute': [
        "#2F3542", "#FF6B81", "#FF4757", "#70A1FF", "#1E90FF",
        "#2ED573", "#FFA502", "#FF6348", "#CED6E0", "#F1F2F6",
        "#FF9FF3", "#FECA57", "#FF7675", "#FD79A8", "#54A0FF"
    ]
}

def generate_procedural_pattern(
    width: int,
    height: int,
    num_colors: int,
    pattern_type: int,
    seed: int
) -> List[List[int]]:
    """Generates an aesthetic, connected pixel-art pattern with color IDs."""
    rng = random.Random(seed)
    np_rng = np.random.RandomState(seed)

    grid = np.zeros((height, width), dtype=int)
    cx, cy = width / 2.0, height / 2.0

    # Pattern styles
    style = pattern_type % 6

    if style == 0:
        # Concentric geometric mandala / avatar
        layers = num_colors
        for r in range(height):
            for c in range(width):
                dx = (c - cx)
                dy = (r - cy)
                dist = np.hypot(dx, dy)
                angle = np.arctan2(dy, dx)
                # Symmetrical angular modulation
                val = dist + 4.0 * np.sin(6 * angle)
                if dist < min(cx, cy) * 0.92:
                    color_id = int((val / (min(cx, cy) / layers))) % (layers - 1) + 2
                    grid[r, c] = color_id

    elif style == 1:
        # Symmetrical character / creature sprite (horizontal symmetry)
        half_w = (width + 1) // 2
        half_grid = np.zeros((height, half_w), dtype=int)

        # Draw main torso/body shape
        body_top = int(height * 0.15)
        body_bot = int(height * 0.85)
        for r in range(body_top, body_bot):
            half_span = int((half_w - 2) * (0.4 + 0.6 * np.sin((r - body_top) / (body_bot - body_top) * np.pi)))
            for c in range(half_span):
                cid = ((r * 3 + c * 2) % (num_colors - 2)) + 2
                half_grid[r, c] = cid

        # Mirror horizontally
        for r in range(height):
            for c in range(half_w):
                val = half_grid[r, c]
                grid[r, c] = val
                grid[r, width - 1 - c] = val

    elif style == 2:
        # Retro landscape / gradient scenery
        for r in range(height):
            ratio = r / float(height)
            if ratio < 0.45:
                # Sky gradient
                cid = int(ratio * (num_colors // 2)) + 2
                grid[r, :] = cid
            elif ratio < 0.70:
                # Mountains / peaks
                for c in range(width):
                    peak_h = 0.45 + 0.15 * np.sin(c * 0.15 + seed) + 0.08 * np.cos(c * 0.3)
                    if ratio >= peak_h:
                        grid[r, c] = (int(c * 0.2) % 3) + (num_colors // 2)
                    else:
                        grid[r, c] = int(ratio * (num_colors // 2)) + 2
            else:
                # Foreground terrain
                grid[r, :] = (num_colors - 2) if (r % 2 == 0) else (num_colors - 1)

    elif style == 3:
        # Pixel-art badge / shield with central crest
        for r in range(height):
            for c in range(width):
                dx = abs(c - cx) / cx
                dy = (r - 4) / float(height - 8)
                if dy >= 0 and dy <= 1.0:
                    shield_w = 0.85 if dy < 0.55 else (0.85 - (dy - 0.55) * 1.6)
                    if dx <= shield_w:
                        # Inside shield
                        if dx > shield_w - 0.12 or dy < 0.08:
                            grid[r, c] = 2 # Shield border
                        else:
                            # Inner quadrant patterns
                            quad = (1 if c >= cx else 0) + (2 if r >= cy else 0)
                            grid[r, c] = (quad % (num_colors - 3)) + 3

    elif style == 4:
        # Cellular labyrinth / pixel mosaic
        scale = 6
        cells = np_rng.randint(2, num_colors + 1, size=(height // scale + 2, width // scale + 2))
        for r in range(height):
            for c in range(width):
                cr = r // scale
                cc = c // scale
                dist_to_center = np.hypot(c - cx, r - cy)
                if dist_to_center < min(cx, cy) * 0.9:
                    grid[r, c] = cells[cr, cc]

    else:
        # Radial starburst / flower mandala
        num_petals = rng.choice([6, 8, 10, 12])
        for r in range(height):
            for c in range(width):
                dx = (c - cx)
                dy = (r - cy)
                dist = np.hypot(dx, dy)
                angle = np.arctan2(dy, dx)
                petal_envelope = min(cx, cy) * (0.4 + 0.45 * (0.5 + 0.5 * np.cos(num_petals * angle)))
                if dist <= petal_envelope:
                    if dist <= min(cx, cy) * 0.22:
                        grid[r, c] = 2 # Core
                    else:
                        cid = int(dist / (min(cx, cy) * 0.9) * (num_colors - 2)) + 3
                        grid[r, c] = min(num_colors, cid)

    # Clean dark outline around fillable pixels
    outline = np.zeros((height, width), dtype=bool)
    for r in range(height):
        for c in range(width):
            if grid[r, c] > 0:
                for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < height and 0 <= nc < width:
                        if grid[nr, nc] == 0:
                            outline[r, c] = True
    for r in range(height):
        for c in range(width):
            if outline[r, c]:
                grid[r, c] = 1 # Outline color ID 1

    return grid.tolist()

def generate_benchmark_dataset(
    count: int = 500,
    output_dir: str = ARTWORKS_DIR,
    base_dataset_dir: str = DATASET_DIR,
    sync_pubspec: bool = True
):
    print(f"\nGenerating {count} benchmark artworks...")
    os.makedirs(output_dir, exist_ok=True)

    # Resolution distribution:
    # 20% 32x32 (simple)
    # 60% 64x64 (normal default)
    # 15% 128x128 (detailed)
    # 5% 256x256 (stress test)
    res_weights = [0.20, 0.60, 0.15, 0.05]
    resolutions = [32, 64, 128, 256]

    total_generated = 0
    categories = CATEGORIES
    cat_count = len(categories)

    for i in range(1, count + 1):
        cat = categories[(i - 1) % cat_count]
        art_id = f"bench_{cat}_{i:04d}"
        art_dir = os.path.join(output_dir, art_id)
        os.makedirs(art_dir, exist_ok=True)

        # Resolution based on distribution
        r_val = random.random()
        cumulative = 0
        target_res = 64
        for res, weight in zip(resolutions, res_weights):
            cumulative += weight
            if r_val <= cumulative:
                target_res = res
                break

        # Color count: between 8 and 20
        num_colors = random.randint(10, 18)

        # Palette
        base_palette = CATEGORY_PALETTES.get(cat, CATEGORY_PALETTES['animals'])
        # Sample colors, with ID 1 always being outline
        sampled_hex = ["#1A1A1A"] + random.sample(base_palette, min(num_colors - 1, len(base_palette)))
        num_colors = len(sampled_hex)

        palette = [{"id": idx + 1, "color": hex_col} for idx, hex_col in enumerate(sampled_hex)]

        # Generate pixel grid
        pixels = generate_procedural_pattern(
            width=target_res,
            height=target_res,
            num_colors=num_colors,
            pattern_type=i,
            seed=10000 + i
        )

        # Title
        title = f"{cat.capitalize()} #{i:03d}"

        # Metadata
        metadata = {
            "id": art_id,
            "title": title,
            "category": cat,
            "width": target_res,
            "height": target_res,
            "colorCount": num_colors,
            "source": {
                "type": "benchmark",
                "url": None,
                "license": "Benchmark Synthetic Test"
            }
        }

        # Coloring Data
        coloring = {
            "id": art_id,
            "title": title,
            "category": cat,
            "width": target_res,
            "height": target_res,
            "palette": palette,
            "pixels": pixels
        }

        # Save metadata.json & coloring.json
        with open(os.path.join(art_dir, 'metadata.json'), 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)

        with open(os.path.join(art_dir, 'coloring.json'), 'w', encoding='utf-8') as f:
            json.dump(coloring, f)

        # Generate preview.webp
        palette_map = {}
        for p in palette:
            h = p['color'].lstrip('#')
            palette_map[p['id']] = tuple(int(h[j:j+2], 16) for j in (0, 2, 4))

        img_arr = np.zeros((target_res, target_res, 4), dtype=np.uint8)
        for r in range(target_res):
            for c in range(target_res):
                cid = pixels[r][c]
                if cid in palette_map:
                    rgb = palette_map[cid]
                    img_arr[r, c] = [rgb[0], rgb[1], rgb[2], 255]
                else:
                    img_arr[r, c] = [0, 0, 0, 0]

        prev_img = Image.fromarray(img_arr, mode='RGBA')
        prev_upscaled = prev_img.resize((256, 256), Image.Resampling.NEAREST)
        prev_upscaled.save(os.path.join(art_dir, 'preview.webp'), 'WEBP')

        total_generated += 1
        if i % 50 == 0 or i == count:
            print(f"  Generated {i}/{count} artworks...")

    print(f"\n[DONE] Generated {total_generated} benchmark artworks.")

    # Re-generate catalog and sync pubspec
    generate_catalog(base_dataset_dir, sync_pubspec=sync_pubspec)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="MAVIE Benchmark Artwork Generator")
    parser.add_argument('--count', type=int, default=500, help="Number of benchmark artworks to generate (e.g. 10, 100, 500)")
    args = parser.parse_args()

    generate_benchmark_dataset(count=args.count)
