import os
import sys
import json
import argparse
import datetime
from typing import Set, Dict, Any
from PIL import Image

from config import (
    DATASET_DIR, ARTWORKS_DIR, LOGS_DIR, CHECKPOINT_FILE,
    DEFAULT_RESOLUTION, DEFAULT_COLORS, CATEGORIES
)
from image_processor import ImageProcessor
from duplicate_detector import DuplicateDetector
from generate_catalog import generate_catalog
from models import SourceInfo

SUPPORTED_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.webp', '.bmp'}

class DatasetPipeline:
    def __init__(
        self,
        input_dir: str,
        output_dir: str = ARTWORKS_DIR,
        dataset_dir: str = DATASET_DIR,
        target_size: int = DEFAULT_RESOLUTION,
        num_colors: int = DEFAULT_COLORS,
        category: str = 'general',
        resume: bool = True
    ):
        self.input_dir = input_dir
        self.output_dir = output_dir
        self.dataset_dir = dataset_dir
        self.target_size = target_size
        self.num_colors = num_colors
        self.category = category
        self.resume = resume

        self.processed_files: Set[str] = set()
        self.duplicate_detector = DuplicateDetector()

        os.makedirs(output_dir, exist_ok=True)
        os.makedirs(LOGS_DIR, exist_ok=True)
        self._load_checkpoint()

    def _load_checkpoint(self):
        if self.resume and os.path.exists(CHECKPOINT_FILE):
            try:
                with open(CHECKPOINT_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.processed_files = set(data.get('processed_files', []))
                    print(f"Loaded checkpoint: {len(self.processed_files)} previously processed files will be skipped.")
            except Exception:
                pass

    def _save_checkpoint(self):
        try:
            with open(CHECKPOINT_FILE, 'w', encoding='utf-8') as f:
                json.dump({
                    "processed_files": list(self.processed_files),
                    "last_updated": datetime.datetime.now().isoformat()
                }, f, indent=2)
        except Exception:
            pass

    def run(self):
        if not os.path.exists(self.input_dir):
            print(f"Error: input directory '{self.input_dir}' does not exist.")
            return

        all_files = []
        for root, _, files in os.walk(self.input_dir):
            for f in sorted(files):
                ext = os.path.splitext(f)[1].lower()
                if ext in SUPPORTED_EXTENSIONS:
                    all_files.append(os.path.join(root, f))

        total_files = len(all_files)
        print(f"\nFound {total_files} candidate image files in '{self.input_dir}'.")

        success_count = 0
        skipped_count = 0
        duplicate_count = 0
        failed_count = 0

        for i, file_path in enumerate(all_files, 1):
            rel_name = os.path.basename(file_path)
            stem = os.path.splitext(rel_name)[0]
            dir_name = os.path.dirname(file_path)
            parent_folder = os.path.basename(dir_name)

            # Check for sidecar metadata
            meta_sidecar_path = os.path.join(dir_name, f"{stem}.meta.json")
            meta_data = {}
            if os.path.exists(meta_sidecar_path):
                try:
                    with open(meta_sidecar_path, 'r', encoding='utf-8') as mf:
                        meta_data = json.load(mf)
                except Exception as e:
                    print(f"  Warning: failed to parse {meta_sidecar_path}: {e}")

            if meta_data or stem.startswith('prod_'):
                artwork_id = stem
            else:
                artwork_id = f"art_{stem}"

            # Checkpoint check
            if self.resume and file_path in self.processed_files:
                skipped_count += 1
                continue

            # Duplicate detection on input image
            try:
                with Image.open(file_path) as img:
                    dup = self.duplicate_detector.check_duplicate(img, artwork_id, file_path)
                    if dup:
                        orig_id, dist = dup
                        print(f"  [{i}/{total_files}] DUPLICATE: {rel_name} matches {orig_id} (dist={dist})")
                        duplicate_count += 1
                        self.processed_files.add(file_path)
                        continue
            except Exception as e:
                print(f"  [{i}/{total_files}] FAILED to inspect: {rel_name} ({e})")
                failed_count += 1
                continue

            # Title and Category resolution
            title = meta_data.get('title') or stem.replace('_', ' ').replace('-', ' ').title()
            category = meta_data.get('category') or (parent_folder if parent_folder in CATEGORIES else self.category)

            # Source info resolution
            if meta_data:
                source = SourceInfo(
                    type=meta_data.get('type', 'original'),
                    url=meta_data.get('source_url', '') or meta_data.get('url', ''),
                    license=meta_data.get('license', 'CC0 1.0 Universal'),
                    author=meta_data.get('author', 'MAVIE'),
                    license_url=meta_data.get('license_url', 'https://creativecommons.org/publicdomain/zero/1.0/'),
                    attribution_required=meta_data.get('attribution_required', False),
                    commercial_use_allowed=meta_data.get('commercial_use_allowed', True),
                    status=meta_data.get('status', 'verified'),
                    source=meta_data.get('source', 'Original Work')
                )
            else:
                source = SourceInfo(
                    type="original",
                    url=None,
                    license="CC0 1.0 Universal",
                    author="MAVIE",
                    status="verified",
                    source="Original Work"
                )

            success, err = ImageProcessor.process(
                image_path=file_path,
                output_dir=self.output_dir,
                artwork_id=artwork_id,
                title=title,
                category=category,
                target_size=self.target_size,
                num_colors=self.num_colors,
                source_info=source
            )

            if success:
                success_count += 1
                self.processed_files.add(file_path)
                print(f"  [{i}/{total_files}] SUCCESS: {artwork_id} ({self.target_size}x{self.target_size})")
            else:
                failed_count += 1
                print(f"  [{i}/{total_files}] REJECTED/ERROR: {rel_name} ({err})")

            if i % 25 == 0:
                self._save_checkpoint()

        self._save_checkpoint()

        print("\n===============================")
        print("   BATCH PROCESSING SUMMARY    ")
        print("===============================")
        print(f"Total Images: {total_files}")
        print(f"Processed:    {success_count}")
        print(f"Skipped:      {skipped_count}")
        print(f"Duplicates:   {duplicate_count}")
        print(f"Failed:       {failed_count}")

        # Update catalog and pubspec
        generate_catalog(self.dataset_dir, sync_pubspec=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="MAVIE Batch Dataset Processor")
    parser.add_argument('--input', type=str, default='input', help="Input images folder")
    parser.add_argument('--output', type=str, default=ARTWORKS_DIR, help="Output artworks folder")
    parser.add_argument('--size', type=int, default=DEFAULT_RESOLUTION, help="Resolution size (32, 64, 128, 256)")
    parser.add_argument('--colors', type=int, default=DEFAULT_COLORS, help="Max palette colors (8 to 24)")
    parser.add_argument('--category', type=str, default='general', help="Category for processed images")
    parser.add_argument('--no-resume', action='store_true', help="Disable checkpoint resume")

    args = parser.parse_args()
    pipeline = DatasetPipeline(
        input_dir=args.input,
        output_dir=args.output,
        target_size=args.size,
        num_colors=args.colors,
        category=args.category,
        resume=not args.no_resume
    )
    pipeline.run()
