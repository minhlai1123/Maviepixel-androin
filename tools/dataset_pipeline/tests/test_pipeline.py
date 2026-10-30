import os
import sys
import unittest
import tempfile
import shutil
import numpy as np
from PIL import Image

# Add pipeline root to python path
TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
PIPELINE_ROOT = os.path.abspath(os.path.join(TESTS_DIR, '..'))
if PIPELINE_ROOT not in sys.path:
    sys.path.insert(0, PIPELINE_ROOT)

from duplicate_detector import DuplicateDetector
from image_processor import ImageProcessor
from benchmark_generator import generate_procedural_pattern, generate_benchmark_dataset
from validate_dataset import DatasetValidator
from generate_catalog import generate_catalog

class TestDatasetPipeline(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.artworks_dir = os.path.join(self.temp_dir, 'artworks')
        os.makedirs(self.artworks_dir, exist_ok=True)

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_duplicate_detector(self):
        detector = DuplicateDetector(threshold=4)

        # Create image A
        img_a = Image.new('RGB', (64, 64), color='red')
        # Add pattern
        arr_a = np.array(img_a)
        arr_a[10:30, 10:30] = [0, 255, 0]
        img_a = Image.fromarray(arr_a)

        # Register A
        res_a = detector.check_duplicate(img_a, "art_a", "dummy_path_a")
        self.assertIsNone(res_a)

        # Exact duplicate
        res_dup = detector.check_duplicate(img_a, "art_dup", "dummy_path_dup")
        self.assertIsNotNone(res_dup)
        self.assertEqual(res_dup[0], "art_a")
        self.assertEqual(res_dup[1], 0) # 0 distance

        # Distinct image B
        img_b = Image.new('RGB', (64, 64), color='blue')
        arr_b = np.array(img_b)
        arr_b[40:60, 40:60] = [255, 255, 0]
        img_b = Image.fromarray(arr_b)
        res_b = detector.check_duplicate(img_b, "art_b", "dummy_path_b")
        self.assertIsNone(res_b)

    def test_image_processor_validation(self):
        # Test 1: Non-existent file
        is_val, reason = ImageProcessor.validate_image(os.path.join(self.temp_dir, "nonexistent.png"))
        self.assertFalse(is_val)

        # Test 2: Uniform blank image
        blank_path = os.path.join(self.temp_dir, "blank.png")
        blank = Image.new('RGB', (64, 64), color=(100, 100, 100))
        blank.save(blank_path)
        is_val, reason = ImageProcessor.validate_image(blank_path)
        self.assertFalse(is_val)
        self.assertIn("uniform", reason.lower())

        # Test 3: Too small (< 16x16)
        small_path = os.path.join(self.temp_dir, "small.png")
        small = Image.new('RGB', (8, 8), color='red')
        small.save(small_path)
        is_val, reason = ImageProcessor.validate_image(small_path)
        self.assertFalse(is_val)

        # Test 4: Valid image
        valid_path = os.path.join(self.temp_dir, "valid.png")
        arr = np.random.randint(0, 255, (64, 64, 3), dtype=np.uint8)
        valid = Image.fromarray(arr)
        valid.save(valid_path)
        is_val, reason = ImageProcessor.validate_image(valid_path)
        self.assertTrue(is_val)

    def test_image_processor_pipeline(self):
        # Create a test input image
        img_path = os.path.join(self.temp_dir, "test_input.png")
        arr = np.zeros((100, 100, 3), dtype=np.uint8)
        arr[:50, :50] = [255, 0, 0]
        arr[50:, :50] = [0, 255, 0]
        arr[:50, 50:] = [0, 0, 255]
        arr[50:, 50:] = [255, 255, 0]
        img = Image.fromarray(arr)
        img.save(img_path)

        success, err = ImageProcessor.process(
            image_path=img_path,
            output_dir=self.artworks_dir,
            artwork_id="test_art_01",
            title="Test Artwork",
            category="objects",
            target_size=32,
            num_colors=8
        )
        self.assertTrue(success)
        self.assertIsNone(err)

        art_dir = os.path.join(self.artworks_dir, "test_art_01")
        self.assertTrue(os.path.exists(os.path.join(art_dir, "metadata.json")))
        self.assertTrue(os.path.exists(os.path.join(art_dir, "coloring.json")))
        self.assertTrue(os.path.exists(os.path.join(art_dir, "preview.webp")))

    def test_procedural_pattern_generation(self):
        pattern = generate_procedural_pattern(
            width=64,
            height=64,
            num_colors=12,
            pattern_type=1,
            seed=42
        )
        self.assertEqual(len(pattern), 64)
        self.assertEqual(len(pattern[0]), 64)
        # Verify color IDs are in valid range [0, 12]
        flat = [val for row in pattern for val in row]
        self.assertTrue(all(0 <= v <= 12 for v in flat))
        self.assertTrue(any(v > 0 for v in flat))

    def test_benchmark_generation_and_validation(self):
        # Generate 10 test benchmark artworks
        generate_benchmark_dataset(
            count=10,
            output_dir=self.artworks_dir,
            base_dataset_dir=self.temp_dir,
            sync_pubspec=False
        )
        catalog_path = os.path.join(self.temp_dir, 'catalog.json')
        self.assertTrue(os.path.exists(catalog_path))

        # Validate with DatasetValidator
        validator = DatasetValidator(dataset_dir=self.temp_dir)
        is_valid = validator.run()
        self.assertTrue(is_valid)
        self.assertEqual(validator.valid_count, 10)
        self.assertEqual(validator.invalid_count, 0)

if __name__ == '__main__':
    unittest.main()
