# MAVIE Dataset Pipeline

A production-grade, offline-first Python dataset processing and validation pipeline designed for the **MAVIE** Pixel Coloring application.

---

## 1. Overview

The pipeline transforms raw images (PNG, JPG, WebP) or algorithmic generators into optimized, quantized pixel art datasets formatted for high-performance rendering in Flutter.

```text
Original Image
      ↓
Image Validation (size, corruption, uniform color check)
      ↓
Alpha Channel & Aspect Ratio Handling (square center crop)
      ↓
Downsample / Pixelation (32×32, 64×64, 128×128, 256×256)
      ↓
Color Quantization (Median Cut / K-Means, 8–24 colors)
      ↓
Palette Extraction & Color ID Mapping (0=empty, 1..N=palette)
      ↓
Preview Image Generation (256×256 nearest-neighbor WebP)
      ↓
Artifact Assembly (metadata.json, coloring.json, preview.webp)
      ↓
Perceptual Duplicate Detection (dHash Hamming distance)
      ↓
Catalog Compilation (catalog.json & dataset_manifest.json)
      ↓
Automatic Asset Sync with Flutter pubspec.yaml
```

---

## 2. Requirements & Installation

Dependencies:
- Python 3.10+
- Pillow >= 10.0.0
- NumPy >= 1.24.0
- SciPy >= 1.10.0

Install via pip:
```bash
pip install -r tools/dataset_pipeline/requirements.txt
```

---

## 3. Dataset Structure

Each artwork is self-contained in its own directory under `assets/dataset/artworks/`:

```text
assets/dataset/
├── artworks/
│   ├── cat_0001/
│   │   ├── metadata.json     # Title, category, dimensions, source info
│   │   ├── coloring.json     # Width, height, palette hex array, pixel ID matrix
│   │   └── preview.webp      # 256x256 pixelated thumbnail preview
│   └── ...
├── catalog.json              # Fast lightweight catalog for Flutter Gallery
└── dataset_manifest.json     # Statistics, category counts, pipeline version
```

### JSON Specifications

#### `coloring.json`
```json
{
  "id": "cat_0001",
  "title": "Cute Cat",
  "category": "animals",
  "width": 64,
  "height": 64,
  "palette": [
    { "id": 1, "color": "#1A1A1A" },
    { "id": 2, "color": "#F4A261" }
  ],
  "pixels": [
    [0, 0, 1, 1, 1, 0],
    [0, 1, 1, 2, 1, 0]
  ]
}
```
* `0`: transparent or non-fillable background cell.
* `1..N`: 1-based index matching `palette[i].id`.

---

## 4. Usage Instructions

### A. Ingesting Production Images

Drop your licensed or original images into an `input/` folder:

```text
input/
├── my_cat.png
├── sunflower.jpg
└── sports_car.webp
```

Run batch processor:
```bash
python tools/dataset_pipeline/process_dataset.py --input input --size 64 --colors 16 --category animals
```

Options:
- `--input <dir>`: source folder (default: `input`)
- `--output <dir>`: output artworks directory (default: `assets/dataset/artworks`)
- `--size <int>`: resolution (32, 64, 128, 256; default: 64)
- `--colors <int>`: max palette colors (8 to 24; default: 16)
- `--category <str>`: target category
- `--no-resume`: disable checkpoint resume

### B. Generating Benchmark Datasets

To benchmark app performance, gallery scrolling, and memory scalability up to 500 artworks without copyright risk:

```bash
# Generate 10 artworks
python tools/dataset_pipeline/benchmark_generator.py --count 10

# Generate 100 artworks
python tools/dataset_pipeline/benchmark_generator.py --count 100

# Generate 500 artworks
python tools/dataset_pipeline/benchmark_generator.py --count 500
```

Benchmark artworks are tagged with `"source": {"type": "benchmark"}`.

### C. Validating the Dataset

To run 100% verification across all artworks, checking schemas, pixel matrix dimensions, palette references, and duplicates:

```bash
python tools/dataset_pipeline/validate_dataset.py
```

### D. Re-compiling Catalog & Syncing Flutter Assets

```bash
python tools/dataset_pipeline/generate_catalog.py
```
This updates `catalog.json`, `dataset_manifest.json`, and automatically adds all newly discovered artwork directories into `pubspec.yaml`.

---

## 5. Automated Tests

Run the complete pipeline unit test suite:
```bash
python -m unittest discover tools/dataset_pipeline/tests
```
