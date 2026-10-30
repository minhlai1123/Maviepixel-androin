import os
import sys
import json
from typing import List, Dict, Tuple
from PIL import Image

from config import DATASET_DIR, ARTWORKS_DIR, CATEGORIES, SUPPORTED_RESOLUTIONS, MIN_COLORS, MAX_COLORS
from duplicate_detector import DuplicateDetector

class DatasetValidator:
    def __init__(self, dataset_dir: str = DATASET_DIR):
        self.dataset_dir = dataset_dir
        self.artworks_dir = os.path.join(dataset_dir, 'artworks')
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.valid_count = 0
        self.invalid_count = 0
        self.duplicate_count = 0
        self.license_verified_count = 0

    def validate_artwork(self, art_id: str, art_path: str, detector: DuplicateDetector) -> bool:
        art_errors = []

        meta_file = os.path.join(art_path, 'metadata.json')
        coloring_file = os.path.join(art_path, 'coloring.json')
        preview_file = os.path.join(art_path, 'preview.webp')

        # 1. File existence
        if not os.path.exists(meta_file):
            art_errors.append(f"{art_id}: missing metadata.json")
        if not os.path.exists(coloring_file):
            art_errors.append(f"{art_id}: missing coloring.json")
        if not os.path.exists(preview_file):
            art_errors.append(f"{art_id}: missing preview.webp")

        if art_errors:
            self.errors.extend(art_errors)
            return False

        # 2. Parse JSONs
        try:
            with open(meta_file, 'r', encoding='utf-8') as f:
                meta = json.load(f)
        except Exception as e:
            self.errors.append(f"{art_id}: corrupt metadata.json ({e})")
            return False

        try:
            with open(coloring_file, 'r', encoding='utf-8') as f:
                coloring = json.load(f)
        except Exception as e:
            self.errors.append(f"{art_id}: corrupt coloring.json ({e})")
            return False

        # 3. ID match
        if meta.get('id') != art_id or coloring.get('id') != art_id:
            art_errors.append(f"{art_id}: ID mismatch between folder and JSON (meta: {meta.get('id')}, coloring: {coloring.get('id')})")

        # 4. Dimensions & Grid validation
        width = coloring.get('width')
        height = coloring.get('height')

        if not isinstance(width, int) or not isinstance(height, int) or width <= 0 or height <= 0:
            art_errors.append(f"{art_id}: invalid dimensions ({width}x{height})")
            self.errors.extend(art_errors)
            return False

        pixels = coloring.get('pixels', [])
        if len(pixels) != height:
            art_errors.append(f"{art_id}: pixel matrix row count ({len(pixels)}) does not match height ({height})")

        palette = coloring.get('palette', [])
        palette_ids = set()
        for c in palette:
            if not isinstance(c, dict) or 'id' not in c or 'color' not in c:
                art_errors.append(f"{art_id}: invalid palette item format")
                continue
            palette_ids.add(c['id'])
            # Check hex format
            hex_str = c['color']
            if not (isinstance(hex_str, str) and (len(hex_str) == 7 or len(hex_str) == 9) and hex_str.startswith('#')):
                art_errors.append(f"{art_id}: invalid hex color '{hex_str}'")

        # Validate pixel matrix cells
        for r_idx, row in enumerate(pixels):
            if len(row) != width:
                art_errors.append(f"{art_id}: row {r_idx} column count ({len(row)}) does not match width ({width})")
                break
            for c_idx, cid in enumerate(row):
                if cid != 0 and cid not in palette_ids:
                    art_errors.append(f"{art_id}: invalid color ID {cid} at ({r_idx}, {c_idx}) not in palette")
                    break

        # 5. Category validation
        category = meta.get('category', '').lower()
        if not category:
            art_errors.append(f"{art_id}: missing category")

        # 6. Source information & License verification
        source = meta.get('source')
        if not isinstance(source, dict) or 'type' not in source:
            art_errors.append(f"{art_id}: missing or invalid source info")
        else:
            author = meta.get('author') or source.get('author')
            license_name = meta.get('license') or source.get('license')
            status = meta.get('status') or source.get('status')
            source_desc = source.get('source') if isinstance(source.get('source'), str) else meta.get('source')

            # Production artworks or non-benchmark artworks require complete verified license info
            is_production = art_id.startswith('prod_') or source.get('type') != 'benchmark'
            if is_production:
                if not author:
                    art_errors.append(f"{art_id}: missing author in metadata")
                if not license_name:
                    art_errors.append(f"{art_id}: missing license in metadata")
                if status != 'verified':
                    art_errors.append(f"{art_id}: license status not verified (found: '{status}')")
                if source.get('type') == 'original' and source_desc != 'Original Work':
                    art_errors.append(f"{art_id}: Original Work must declare source='Original Work'")

                if not art_errors and status == 'verified':
                    self.license_verified_count += 1
            elif status == 'verified':
                self.license_verified_count += 1

        # 7. Preview image validation
        try:
            with Image.open(preview_file) as p_img:
                p_img.verify()
            with Image.open(preview_file) as p_img:
                # Check duplicate using preview
                dup = detector.check_duplicate(p_img, art_id, preview_file)
                if dup:
                    orig_id, dist = dup
                    if dist == 0:
                        art_errors.append(f"{art_id}: exact duplicate of {orig_id} (distance=0)")
                        self.duplicate_count += 1
                    else:
                        self.warnings.append(f"{art_id}: potential near-duplicate of {orig_id} (distance={dist})")
        except Exception as e:
            art_errors.append(f"{art_id}: preview image corrupted ({e})")

        if art_errors:
            self.errors.extend(art_errors)
            return False

        return True

    def validate_catalog_consistency(self) -> bool:
        catalog_path = os.path.join(self.dataset_dir, 'catalog.json')
        if not os.path.exists(catalog_path):
            self.errors.append("catalog.json is missing")
            return False

        try:
            with open(catalog_path, 'r', encoding='utf-8') as f:
                catalog = json.load(f)
        except Exception as e:
            self.errors.append(f"catalog.json is corrupted: {e}")
            return False

        artworks = catalog.get('artworks', [])
        catalog_ids = set()

        for item in artworks:
            art_id = item.get('id')
            if not art_id:
                self.errors.append("catalog contains entry with no ID")
                continue
            if art_id in catalog_ids:
                self.errors.append(f"catalog contains duplicate ID: {art_id}")
            catalog_ids.add(art_id)

            # Check that files referenced exist
            prev = os.path.join(self.dataset_dir, item.get('preview', ''))
            data = os.path.join(self.dataset_dir, item.get('data', ''))
            if not os.path.exists(prev):
                self.errors.append(f"catalog entry {art_id}: preview file does not exist ({prev})")
            if not os.path.exists(data):
                self.errors.append(f"catalog entry {art_id}: data file does not exist ({data})")

        return len(self.errors) == 0

    def run(self) -> bool:
        print("\n==============================")
        print("   MAVIE DATASET VALIDATION   ")
        print("==============================")

        if not os.path.exists(self.artworks_dir):
            print(f"Error: Artworks directory '{self.artworks_dir}' does not exist.")
            return False

        art_folders = sorted(os.listdir(self.artworks_dir))
        total_folders = len(art_folders)
        print(f"Total artwork folders discovered: {total_folders}")

        detector = DuplicateDetector()

        for folder in art_folders:
            folder_path = os.path.join(self.artworks_dir, folder)
            if not os.path.isdir(folder_path):
                continue

            if self.validate_artwork(folder, folder_path, detector):
                self.valid_count += 1
            else:
                self.invalid_count += 1

        # Check catalog consistency
        self.validate_catalog_consistency()

        print("\nValidation Results:")
        print(f"  Total:            {self.valid_count + self.invalid_count}")
        print(f"  Valid:            {self.valid_count}")
        print(f"  Invalid:          {self.invalid_count}")
        print(f"  Duplicate:        {self.duplicate_count}")
        print(f"  License Verified: {self.license_verified_count}")
        print(f"  Warnings:         {len(self.warnings)}")

        if self.warnings:
            print("\nWarnings:")
            for w in self.warnings[:10]:
                print(f"  - {w}")
            if len(self.warnings) > 10:
                print(f"  ... and {len(self.warnings) - 10} more warnings")

        if self.errors:
            print("\nErrors Found:")
            for e in self.errors[:20]:
                print(f"  - {e}")
            if len(self.errors) > 20:
                print(f"  ... and {len(self.errors) - 20} more errors")
            return False
        else:
            print("\n[PASSED] All artworks and catalog passed validation!")
            return True

if __name__ == '__main__':
    validator = DatasetValidator()
    success = validator.run()
    sys.exit(0 if success else 1)
