import os
import json
import datetime
from typing import Tuple, List, Optional, Dict
from PIL import Image
import numpy as np

from config import (
    MIN_COLORS, MAX_COLORS, DEFAULT_COLORS,
    LOG_SUCCESS, LOG_ERROR, LOG_REJECTED
)
from models import ColorEntry, SourceInfo, ArtworkMetadata, ColoringData

def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02X}{g:02X}{b:02X}"

def hex_to_rgb(hex_str: str) -> Tuple[int, int, int]:
    clean = hex_str.lstrip('#')
    return tuple(int(clean[i:i+2], 16) for i in (0, 2, 4))

class ImageProcessor:
    @staticmethod
    def validate_image(image_path: str) -> Tuple[bool, Optional[str]]:
        """Validate if file is a usable image. Returns (is_valid, rejection_reason)."""
        if not os.path.exists(image_path):
            return False, "File does not exist"

        try:
            with Image.open(image_path) as img:
                img.verify()
            # Reopen after verify
            with Image.open(image_path) as img:
                w, h = img.size
                if w < 16 or h < 16:
                    return False, f"Image dimensions too small: {w}x{h} (minimum 16x16)"
                # Check for empty / zero-size
                if w == 0 or h == 0:
                    return False, "Image has zero dimension"
                # Check if completely uniform
                stat = img.convert('RGB').getextrema()
                if all(min_val == max_val for min_val, max_val in stat):
                    return False, "Image is completely uniform/blank single color"
            return True, None
        except Exception as e:
            return False, f"Corrupted or unsupported image file: {str(e)}"

    @staticmethod
    def log_rejection(file_path: str, stage: str, reason: str):
        os.makedirs(os.path.dirname(LOG_REJECTED), exist_ok=True)
        timestamp = datetime.datetime.now().isoformat()
        with open(LOG_REJECTED, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] REJECTED: file='{file_path}', stage='{stage}', reason='{reason}'\n")

    @staticmethod
    def log_error(file_path: str, stage: str, error: str):
        os.makedirs(os.path.dirname(LOG_ERROR), exist_ok=True)
        timestamp = datetime.datetime.now().isoformat()
        with open(LOG_ERROR, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: file='{file_path}', stage='{stage}', error='{error}'\n")

    @staticmethod
    def log_success(artwork_id: str, output_dir: str):
        os.makedirs(os.path.dirname(LOG_SUCCESS), exist_ok=True)
        timestamp = datetime.datetime.now().isoformat()
        with open(LOG_SUCCESS, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] SUCCESS: id='{artwork_id}', path='{output_dir}'\n")

    @classmethod
    def process(
        cls,
        image_path: str,
        output_dir: str,
        artwork_id: str,
        title: str,
        category: str,
        target_size: int = 64,
        num_colors: int = DEFAULT_COLORS,
        source_info: Optional[SourceInfo] = None
    ) -> Tuple[bool, Optional[str]]:
        """
        Processes an input image into a complete pixel artwork dataset entry.
        Generates metadata.json, coloring.json, and preview.webp.
        """
        # Step 1: Validation
        is_valid, reason = cls.validate_image(image_path)
        if not is_valid:
            cls.log_rejection(image_path, "Validation", reason or "Invalid image")
            return False, reason

        num_colors = max(MIN_COLORS, min(MAX_COLORS, num_colors))

        try:
            with Image.open(image_path) as img:
                # Step 2: Alpha Handling
                has_alpha = ('A' in img.getbands())
                img_rgba = img.convert('RGBA')
                w, h = img_rgba.size

                # Step 3: Aspect Fit / Square Center Crop
                crop_size = min(w, h)
                left = (w - crop_size) // 2
                top = (h - crop_size) // 2
                cropped = img_rgba.crop((left, top, left + crop_size, top + crop_size))

                # Step 4: Downsampling / Pixelation
                if w == target_size and h == target_size:
                    pixelated = cropped
                elif crop_size % target_size == 0:
                    pixelated = cropped.resize((target_size, target_size), Image.Resampling.NEAREST)
                else:
                    pixelated = cropped.resize((target_size, target_size), Image.Resampling.LANCZOS)
                pixel_array = np.array(pixelated)

                # Separate alpha mask: alpha < 128 is transparent background (ID 0)
                alpha_channel = pixel_array[:, :, 3]
                is_opaque = alpha_channel >= 128

                # Step 5: Color Extraction & Quantization
                opaque_pixels = pixel_array[is_opaque][:, :3]
                unique_rgbs = []
                if len(opaque_pixels) > 0:
                    from collections import Counter
                    counts = Counter([tuple(p) for p in opaque_pixels])
                    unique_rgbs = [c for c, _ in counts.most_common()]

                if 0 < len(unique_rgbs) <= num_colors:
                    # Clean pixel art palette: exact colors without loss or shift
                    palette_entries: List[ColorEntry] = [
                        ColorEntry(id=idx + 1, color=rgb_to_hex(*rgb))
                        for idx, rgb in enumerate(unique_rgbs)
                    ]
                    color_lookup = {rgb: idx + 1 for idx, rgb in enumerate(unique_rgbs)}

                    pixel_matrix: List[List[int]] = []
                    for r in range(target_size):
                        row_data = []
                        for c in range(target_size):
                            if has_alpha and not is_opaque[r, c]:
                                row_data.append(0)  # Transparent
                            else:
                                rgb = tuple(pixel_array[r, c, :3])
                                row_data.append(color_lookup.get(rgb, 1))
                        pixel_matrix.append(row_data)
                else:
                    # Quantize using Median Cut with dither=NONE to avoid pixel-art noise
                    opaque_rgb = pixel_array[:, :, :3]
                    rgb_image = Image.fromarray(opaque_rgb, mode='RGB')
                    quantized = rgb_image.quantize(colors=num_colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
                    palette_raw = quantized.getpalette()[:num_colors * 3]

                    color_map: Dict[int, int] = {}
                    palette_entries: List[ColorEntry] = []
                    unique_hexes: Dict[str, int] = {}

                    for raw_idx in range(num_colors):
                        r = palette_raw[raw_idx * 3]
                        g = palette_raw[raw_idx * 3 + 1]
                        b = palette_raw[raw_idx * 3 + 2]
                        hex_str = rgb_to_hex(r, g, b)

                        if hex_str in unique_hexes:
                            color_map[raw_idx] = unique_hexes[hex_str]
                        else:
                            color_id = len(palette_entries) + 1
                            unique_hexes[hex_str] = color_id
                            color_map[raw_idx] = color_id
                            palette_entries.append(ColorEntry(id=color_id, color=hex_str))

                    quantized_array = np.array(quantized)
                    pixel_matrix: List[List[int]] = []

                    for r in range(target_size):
                        row_data = []
                        for c in range(target_size):
                            if has_alpha and not is_opaque[r, c]:
                                row_data.append(0)  # Transparent
                            else:
                                raw_idx = quantized_array[r, c]
                                color_id = color_map.get(raw_idx, 1)
                                row_data.append(color_id)
                        pixel_matrix.append(row_data)

                # Step 7: Build Data Models
                if source_info is None:
                    source_info = SourceInfo(type="original", url=None, license="CC0")

                metadata = ArtworkMetadata(
                    id=artwork_id,
                    title=title,
                    category=category,
                    width=target_size,
                    height=target_size,
                    colorCount=len(palette_entries),
                    source=source_info
                )

                coloring = ColoringData(
                    id=artwork_id,
                    title=title,
                    category=category,
                    width=target_size,
                    height=target_size,
                    palette=palette_entries,
                    pixels=pixel_matrix
                )

                # Step 8: Save Output Files
                artwork_dir = os.path.join(output_dir, artwork_id)
                os.makedirs(artwork_dir, exist_ok=True)

                # Save metadata.json
                meta_path = os.path.join(artwork_dir, 'metadata.json')
                with open(meta_path, 'w', encoding='utf-8') as f:
                    json.dump(metadata.to_dict(), f, indent=2)

                # Save coloring.json
                coloring_path = os.path.join(artwork_dir, 'coloring.json')
                with open(coloring_path, 'w', encoding='utf-8') as f:
                    json.dump(coloring.to_dict(), f, indent=2)

                # Step 9: Generate preview.webp
                # Render exact pixel grid to RGBA Image and upscale with Nearest Neighbor to 256x256
                preview_rgba = np.zeros((target_size, target_size, 4), dtype=np.uint8)
                color_lookup = {ce.id: hex_to_rgb(ce.color) for ce in palette_entries}

                for r in range(target_size):
                    for c in range(target_size):
                        cid = pixel_matrix[r][c]
                        if cid in color_lookup:
                            rgb = color_lookup[cid]
                            preview_rgba[r, c] = [rgb[0], rgb[1], rgb[2], 255]
                        else:
                            preview_rgba[r, c] = [0, 0, 0, 0]

                preview_img = Image.fromarray(preview_rgba, mode='RGBA')
                preview_upscaled = preview_img.resize((256, 256), Image.Resampling.NEAREST)
                preview_path = os.path.join(artwork_dir, 'preview.webp')
                preview_upscaled.save(preview_path, 'WEBP')

                cls.log_success(artwork_id, artwork_dir)
                return True, None

        except Exception as e:
            cls.log_error(image_path, "Processing", str(e))
            return False, str(e)
