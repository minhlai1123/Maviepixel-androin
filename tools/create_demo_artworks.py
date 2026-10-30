import os
import json
import numpy as np
from PIL import Image

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def save_artwork(artwork_dir, metadata, coloring_data):
    os.makedirs(artwork_dir, exist_ok=True)
    
    # Save metadata.json
    with open(os.path.join(artwork_dir, 'metadata.json'), 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=2)
        
    # Save coloring.json
    with open(os.path.join(artwork_dir, 'coloring.json'), 'w', encoding='utf-8') as f:
        json.dump(coloring_data, f, indent=2)
        
    # Generate preview.webp
    width = coloring_data['width']
    height = coloring_data['height']
    palette_map = {c['id']: hex_to_rgb(c['color']) for c in coloring_data['palette']}
    
    pixels = coloring_data['pixels']
    img_data = np.zeros((height, width, 4), dtype=np.uint8)
    
    for r in range(height):
        for c in range(width):
            color_id = pixels[r][c]
            if color_id in palette_map:
                rgb = palette_map[color_id]
                img_data[r, c] = [rgb[0], rgb[1], rgb[2], 255]
            else:
                img_data[r, c] = [0, 0, 0, 0] # transparent
                
    img = Image.fromarray(img_data, mode='RGBA')
    # Upscale with nearest neighbor to 256x256 for crisp pixel art preview
    preview = img.resize((256, 256), Image.Resampling.NEAREST)
    preview.save(os.path.join(artwork_dir, 'preview.webp'), 'WEBP')
    print(f"Saved demo artwork: {metadata['id']} ({width}x{height})")

def create_heart_32():
    # 32x32 Heart Artwork (cute category)
    palette = [
        {"id": 1, "color": "#2B1E23"}, # Outline dark
        {"id": 2, "color": "#E63946"}, # Deep Red
        {"id": 3, "color": "#FF4D6D"}, # Bright Rose
        {"id": 4, "color": "#FF758F"}, # Pink
        {"id": 5, "color": "#FFAFCC"}, # Light Pink
        {"id": 6, "color": "#FFFFFF"}, # White highlight
        {"id": 7, "color": "#FFD166"}, # Gold sparkle
        {"id": 8, "color": "#FFB703"}  # Deep gold
    ]
    
    pixels = [[0 for _ in range(32)] for _ in range(32)]
    
    # Draw heart shape
    # Center around (16, 16)
    for r in range(32):
        for c in range(32):
            # Mathematical heart formula normalized
            x = (c - 16) / 10.0
            y = -(r - 14) / 10.0
            # (x^2 + y^2 - 1)^3 - x^2 * y^3 <= 0
            val = (x**2 + y**2 - 1.0)**3 - (x**2) * (y**3)
            if val <= 0:
                # Shading based on radius and position
                dist_top_left = np.hypot(c - 12, r - 10)
                if dist_top_left < 3.0:
                    pixels[r][c] = 6 # White highlight
                elif dist_top_left < 6.0:
                    pixels[r][c] = 5 # Light pink
                elif y > 0:
                    pixels[r][c] = 4 # Pink
                elif y > -0.5:
                    pixels[r][c] = 3 # Rose
                else:
                    pixels[r][c] = 2 # Deep red
                    
    # Add dark outline
    outline = [[0 for _ in range(32)] for _ in range(32)]
    for r in range(32):
        for c in range(32):
            if pixels[r][c] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < 32 and 0 <= nc < 32:
                        if pixels[nr][nc] == 0:
                            outline[r][c] = 1
    for r in range(32):
        for c in range(32):
            if outline[r][c] == 1:
                pixels[r][c] = 1
                
    # Add sparkles
    sparkle_coords = [(6, 5), (5, 6), (7, 6), (6, 7), (24, 25), (25, 24), (23, 24), (24, 23)]
    for r, c in sparkle_coords:
        if 0 <= r < 32 and 0 <= c < 32 and pixels[r][c] == 0:
            pixels[r][c] = 7
    if pixels[6][6] == 0: pixels[6][6] = 8
    if pixels[24][24] == 0: pixels[24][24] = 8

    metadata = {
        "id": "heart_0001",
        "title": "Pixel Heart",
        "category": "cute",
        "width": 32,
        "height": 32,
        "colorCount": len(palette),
        "source": {
            "type": "original",
            "url": None,
            "license": "CC0 / Public Domain"
        }
    }
    
    coloring = {
        "id": "heart_0001",
        "title": "Pixel Heart",
        "category": "cute",
        "width": 32,
        "height": 32,
        "palette": palette,
        "pixels": pixels
    }
    return metadata, coloring

def create_cat_64():
    # 64x64 Cute Cat (animals category)
    palette = [
        {"id": 1, "color": "#1A1A1A"}, # Black outline
        {"id": 2, "color": "#F4A261"}, # Orange fur base
        {"id": 3, "color": "#E76F51"}, # Dark orange shading
        {"id": 4, "color": "#E9C46A"}, # Light orange
        {"id": 5, "color": "#FFFFFF"}, # White muzzle/chest
        {"id": 6, "color": "#E0E0E0"}, # White shadow
        {"id": 7, "color": "#2A9D8F"}, # Emerald green eyes
        {"id": 8, "color": "#264653"}, # Eye pupil
        {"id": 9, "color": "#F4A261"}, # Inner ear
        {"id": 10, "color": "#E76F51"}, # Nose
        {"id": 11, "color": "#F8EDEB"}, # Whisker white
        {"id": 12, "color": "#FFCAD4"}  # Pink blush
    ]
    
    pixels = [[0 for _ in range(64)] for _ in range(64)]
    
    # Head circle around (32, 34), radius 20
    for r in range(64):
        for c in range(64):
            dist = np.hypot(c - 32, r - 34)
            if dist < 20:
                pixels[r][c] = 2 # Orange fur
                if dist > 17:
                    pixels[r][c] = 3 # Fur shadow
                elif c < 28 and r < 30:
                    pixels[r][c] = 4 # Highlight
                    
    # Ears (triangles)
    # Left ear: apex at (18, 12), base around (14, 22) to (24, 20)
    for r in range(12, 26):
        for c in range(14, 26):
            if (c - 14) * 1.5 >= (r - 12) and (26 - c) * 1.5 >= (r - 12):
                pixels[r][c] = 2
                if (c - 16) * 1.4 >= (r - 15) and (24 - c) * 1.4 >= (r - 15) and r > 15:
                    pixels[r][c] = 12 # Inner pink ear
                    
    # Right ear: apex at (46, 12), base around (40, 20) to (50, 22)
    for r in range(12, 26):
        for c in range(38, 50):
            if (c - 38) * 1.5 >= (r - 12) and (50 - c) * 1.5 >= (r - 12):
                pixels[r][c] = 2
                if (c - 40) * 1.4 >= (r - 15) and (48 - c) * 1.4 >= (r - 15) and r > 15:
                    pixels[r][c] = 12 # Inner pink ear
                    
    # White muzzle: ellipse around (32, 42)
    for r in range(35, 48):
        for c in range(24, 41):
            if ((c - 32)/8.0)**2 + ((r - 42)/5.0)**2 <= 1.0:
                pixels[r][c] = 5
                
    # Eyes: Left at (24, 32), Right at (40, 32)
    for er, ec in [(32, 24), (32, 40)]:
        for dr in range(-3, 4):
            for dc in range(-3, 4):
                if dr**2 + dc**2 <= 9:
                    pixels[er + dr][ec + dc] = 7 # Green
                if dr**2 + dc**2 <= 2:
                    pixels[er + dr][ec + dc] = 8 # Pupil
        # Eye highlight
        pixels[er - 1][ec - 1] = 5
        
    # Nose at (32, 39)
    pixels[39][32] = 10
    pixels[39][31] = 10
    pixels[39][33] = 10
    pixels[40][32] = 10
    
    # Cheeks blush
    for r in range(37, 40):
        for c in range(18, 22):
            pixels[r][c] = 12
        for c in range(43, 47):
            pixels[r][c] = 12

    # Outline
    outline = [[0 for _ in range(64)] for _ in range(64)]
    for r in range(64):
        for c in range(64):
            if pixels[r][c] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < 64 and 0 <= nc < 64:
                        if pixels[nr][nc] == 0:
                            outline[r][c] = 1
    for r in range(64):
        for c in range(64):
            if outline[r][c] == 1:
                pixels[r][c] = 1

    metadata = {
        "id": "cat_0001",
        "title": "Orange Kitty",
        "category": "animals",
        "width": 64,
        "height": 64,
        "colorCount": len(palette),
        "source": {
            "type": "original",
            "url": None,
            "license": "CC0 / Public Domain"
        }
    }
    coloring = {
        "id": "cat_0001",
        "title": "Orange Kitty",
        "category": "animals",
        "width": 64,
        "height": 64,
        "palette": palette,
        "pixels": pixels
    }
    return metadata, coloring

def create_flower_128():
    # 128x128 Sunflower (flowers category)
    palette = [
        {"id": 1, "color": "#1C140E"}, # Outline Dark
        {"id": 2, "color": "#582F0E"}, # Seed center dark
        {"id": 3, "color": "#7F4F24"}, # Seed center medium
        {"id": 4, "color": "#936639"}, # Seed center light
        {"id": 5, "color": "#D4A373"}, # Center texture
        {"id": 6, "color": "#FFB703"}, # Petal base gold
        {"id": 7, "color": "#FB8500"}, # Petal orange shadow
        {"id": 8, "color": "#FFC300"}, # Petal bright yellow
        {"id": 9, "color": "#FFD60A"}, # Petal highlight yellow
        {"id": 10, "color": "#FFF3B0"}, # Tip highlight
        {"id": 11, "color": "#283618"}, # Stem dark green
        {"id": 12, "color": "#606C38"}, # Leaf mid green
        {"id": 13, "color": "#A3B18A"}, # Leaf light green
        {"id": 14, "color": "#DDA15E"}  # Accent warm
    ]
    
    pixels = [[0 for _ in range(128)] for _ in range(128)]
    
    # Stem
    for r in range(64, 120):
        for c in range(61, 67):
            pixels[r][c] = 11
            if c > 63:
                pixels[r][c] = 12
                
    # Leaves
    # Left leaf
    for r in range(80, 105):
        for c in range(25, 63):
            # leaf shape
            dx = (c - 45) / 18.0
            dy = (r - 92) / 10.0
            if dx**2 + dy**2 <= 1.0:
                pixels[r][c] = 12
                if dy < 0: pixels[r][c] = 13
                
    # Right leaf
    for r in range(90, 115):
        for c in range(65, 105):
            dx = (c - 85) / 18.0
            dy = (r - 102) / 10.0
            if dx**2 + dy**2 <= 1.0:
                pixels[r][c] = 12
                if dy < 0: pixels[r][c] = 13

    # Petals (16 petals radiating from center (64, 54))
    cx, cy = 64, 54
    num_petals = 16
    for i in range(num_petals):
        angle = i * (2 * np.pi / num_petals)
        # Petal length 35, width 10
        for step in range(16, 40):
            px = int(cx + step * np.cos(angle))
            py = int(cy + step * np.sin(angle))
            # draw petal width
            perp_angle = angle + np.pi/2
            half_w = int(5 * np.sin((step - 16) / 24.0 * np.pi))
            for w in range(-half_w, half_w + 1):
                pxx = int(px + w * np.cos(perp_angle))
                pyy = int(py + w * np.sin(perp_angle))
                if 0 <= pxx < 128 and 0 <= pyy < 128:
                    if step > 32:
                        pixels[pyy][pxx] = 10 # tip
                    elif step > 24:
                        pixels[pyy][pxx] = 9 # highlight
                    else:
                        pixels[pyy][pxx] = 6 # gold
                        
    # Center disc: radius 18 around (64, 54)
    for r in range(cy - 20, cy + 21):
        for c in range(cx - 20, cx + 21):
            dist = np.hypot(c - cx, r - cy)
            if dist <= 18:
                if dist > 14:
                    pixels[r][c] = 2
                elif dist > 10:
                    pixels[r][c] = 3
                elif dist > 5:
                    pixels[r][c] = 4
                else:
                    pixels[r][c] = 5
                # Add seed texture pattern
                if (r + c) % 3 == 0:
                    pixels[r][c] = 2

    # Outline
    outline = [[0 for _ in range(128)] for _ in range(128)]
    for r in range(128):
        for c in range(128):
            if pixels[r][c] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < 128 and 0 <= nc < 128:
                        if pixels[nr][nc] == 0:
                            outline[r][c] = 1
    for r in range(128):
        for c in range(128):
            if outline[r][c] == 1:
                pixels[r][c] = 1

    metadata = {
        "id": "flower_0001",
        "title": "Sun Flower",
        "category": "flowers",
        "width": 128,
        "height": 128,
        "colorCount": len(palette),
        "source": {
            "type": "original",
            "url": None,
            "license": "CC0 / Public Domain"
        }
    }
    coloring = {
        "id": "flower_0001",
        "title": "Sun Flower",
        "category": "flowers",
        "width": 128,
        "height": 128,
        "palette": palette,
        "pixels": pixels
    }
    return metadata, coloring

def main():
    base_dir = os.path.join('assets', 'dataset', 'artworks')
    os.makedirs(base_dir, exist_ok=True)
    
    artworks = [
        create_heart_32(),
        create_cat_64(),
        create_flower_128()
    ]
    
    catalog_items = []
    for meta, coloring in artworks:
        art_id = meta['id']
        art_dir = os.path.join(base_dir, art_id)
        save_artwork(art_dir, meta, coloring)
        
        catalog_items.append({
            "id": art_id,
            "title": meta['title'],
            "category": meta['category'],
            "width": meta['width'],
            "height": meta['height'],
            "colorCount": meta['colorCount'],
            "preview": f"artworks/{art_id}/preview.webp",
            "data": f"artworks/{art_id}/coloring.json"
        })
        
    catalog = {
        "version": 1,
        "total": len(catalog_items),
        "artworks": catalog_items
    }
    
    catalog_path = os.path.join('assets', 'dataset', 'catalog.json')
    with open(catalog_path, 'w', encoding='utf-8') as f:
        json.dump(catalog, f, indent=2)
    print(f"Catalog saved with {len(catalog_items)} artworks: {catalog_path}")

if __name__ == '__main__':
    main()
