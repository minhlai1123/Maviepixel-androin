import os
import datetime
from PIL import Image
import numpy as np
from typing import Dict, Tuple, Optional
from config import DUPLICATE_HAMMING_THRESHOLD, DHASH_SIZE, LOG_DUPLICATE

class DuplicateDetector:
    def __init__(self, threshold: int = DUPLICATE_HAMMING_THRESHOLD, hash_size: int = DHASH_SIZE):
        self.threshold = threshold
        self.hash_size = hash_size
        # Map: artwork_id -> (64-bit int hash, source_path)
        self.hashes: Dict[str, Tuple[int, str]] = {}

    @staticmethod
    def compute_dhash(image: Image.Image, hash_size: int = 8) -> int:
        """Compute difference hash (dHash) as a 64-bit integer."""
        # Resize to (hash_size + 1, hash_size) in grayscale
        resized = image.convert('L').resize((hash_size + 1, hash_size), Image.Resampling.BILINEAR)
        pixels = np.array(resized)
        # Compare adjacent pixels in each row
        diff = pixels[:, 1:] > pixels[:, :-1]
        # Flatten to 64-bit integer
        diff_flat = diff.flatten()
        hash_val = 0
        for bit in diff_flat:
            hash_val = (hash_val << 1) | int(bit)
        return hash_val

    @staticmethod
    def hamming_distance(h1: int, h2: int) -> int:
        """Calculate bit difference between two 64-bit integers."""
        return bin(h1 ^ h2).count('1')

    def check_duplicate(self, image: Image.Image, artwork_id: str, source_path: str) -> Optional[Tuple[str, int]]:
        """
        Check if image is a duplicate of any already registered image.
        Returns (matched_artwork_id, hamming_distance) if duplicate, else None.
        """
        img_hash = self.compute_dhash(image, self.hash_size)

        for existing_id, (existing_hash, existing_path) in self.hashes.items():
            dist = self.hamming_distance(img_hash, existing_hash)
            if dist <= self.threshold:
                # Log duplicate
                self._log_duplicate(artwork_id, source_path, existing_id, existing_path, dist)
                return (existing_id, dist)

        # Not duplicate: register
        self.hashes[artwork_id] = (img_hash, source_path)
        return None

    def register_hash(self, artwork_id: str, img_hash: int, source_path: str):
        self.hashes[artwork_id] = (img_hash, source_path)

    def _log_duplicate(self, new_id: str, new_path: str, orig_id: str, orig_path: str, dist: int):
        os.makedirs(os.path.dirname(LOG_DUPLICATE), exist_ok=True)
        timestamp = datetime.datetime.now().isoformat()
        line = f"[{timestamp}] DUPLICATE: '{new_id}' ({new_path}) matches '{orig_id}' ({orig_path}) with Hamming distance {dist}\n"
        with open(LOG_DUPLICATE, 'a', encoding='utf-8') as f:
            f.write(line)
