# MAVIE Dataset Report — Phase 3.3 (500 Production Artworks)

This report provides detailed statistics, quality metrics, and category distributions for the MAVIE Pixel Coloring dataset following Phase 3.3 dataset expansion (**500 Production Artworks**).

---

## 1. Executive Summary

- **Active Production Dataset**: **500 Production Artworks** (Target achieved: 100 → 500)
- **Archived Benchmark Dataset**: **503 Benchmark Artworks** (Preserved 100% intact in `assets/benchmark_backup/artworks/`)
- **Preserved Existing Artworks**: **100 Phase 3.2 Artworks** (`prod_*_0001` – `prod_*_0010`) 100% intact
- **Validation Status**: **100% PASS** (500 / 500 Valid, 0 Invalid, 0 Duplicate, 500 License Verified)
- **Total Asset Files**: 1,500 active files (`metadata.json`, `coloring.json`, `preview.webp`)
- **Total Active Dataset Size**: ~21.35 MB (22,391,229 bytes)
- **Average Size Per Artwork**: ~43.73 KB
- **Catalog Load Performance**: 29 ms (Target: < 500 ms)
- **License Standard**: 100% CC0 1.0 Universal (Original Pixel Art authored for MAVIE)

---

## 2. Category Distribution (500 Artworks)

The active production dataset spans all 10 standard categories with exactly 50 artworks each:

| Category | Artworks Count | Percentage | ID Range | Sample Highlights |
| :--- | :---: | :---: | :--- | :--- |
| **Animals** | 50 | 10.0% | `prod_animals_0001` – `0050` | Shiba Inu, Barn Owl, Tree Frog, Lion, Bald Eagle, Honeybee, Chameleon |
| **Buildings** | 50 | 10.0% | `prod_buildings_0001` – `0050` | Cozy Lighthouse, Medieval Castle, Torii Gate, Taj Mahal, Windmill, Sky Scraper |
| **Cute** | 50 | 10.0% | `prod_cute_0001` – `0050` | Boba Milk Tea, Sleeping Fox, Corgi Butt, Rainbow Cupcake, Chibi Axolotl |
| **Fantasy** | 50 | 10.0% | `prod_fantasy_0001` – `0050` | Wizard Potion, Treasure Chest, Elixir Flask, Fairy Ring Mushroom, Dragon Egg |
| **Flowers** | 50 | 10.0% | `prod_flowers_0001` – `0050` | Cherry Blossom, Water Lily, Red Tulip, Lotus Blossom, Magnolia, Black-Eyed Susan |
| **Food** | 50 | 10.0% | `prod_food_0001` – `0050` | Delicious Ramen, Stacked Pancakes, Nachos Supreme, Apple Pie, Green Smoothie |
| **Nature** | 50 | 10.0% | `prod_nature_0001` – `0050` | Fuji Sunset, Desert Oasis, Aurora Borealis, Misty Pine Forest, Coral Reef |
| **Objects** | 50 | 10.0% | `prod_objects_0001` – `0050` | Retro Cassette, Rotary Telephone, Hourglass Brass, Kerosene Lantern, Snowglobe |
| **Sports** | 50 | 10.0% | `prod_sports_0001` – `0050` | Retro Skateboard, Boxing Gloves, Badminton Shuttlecock, Kettlebell, Cycling |
| **Vehicles** | 50 | 10.0% | `prod_vehicles_0001` – `0050` | Retro Camper Van, Sailboat, Yellow Submarine, Steam Locomotive, Mountain Bike |
| **Total** | **500** | **100.0%** | | **50 artworks / category × 10 categories** |

---

## 3. Resolution Breakdown

| Resolution | Purpose | Count | Percentage |
| :--- | :--- | :---: | :---: |
| **64 × 64** | Standard Production Pixel Art | 500 | 100.0% |
| **Total** | | **500** | **100.0%** |

---

## 4. Color Palette Distribution

All 500 production artworks strictly adhere to the 8–24 color quantization rule, with average palette size of 10.01 colors:

| Palette Size | Description | Count | Percentage |
| :--- | :--- | :---: | :---: |
| **8 colors** | Minimalist / Crisp outlines | 63 | 12.6% |
| **9 colors** | Clean Pixel Art | 130 | 26.0% |
| **10 colors** | Standard Optimal Balance | 164 | 32.8% |
| **11 colors** | Rich Pixel Art | 67 | 13.4% |
| **12 colors** | Detailed Composition | 45 | 9.0% |
| **13 colors** | Complex Shading | 20 | 4.0% |
| **14 colors** | Multi-Tone Masterpiece | 9 | 1.8% |
| **15 colors** | Rich Scenic Landscape | 2 | 0.4% |
| **Total** | | **500** | **100.0%** |

- **Minimum Palette Size**: 8 colors
- **Maximum Palette Size**: 15 colors
- **Average Palette Size**: 10.01 colors

---

## 5. Duplicate Detection & Silhouette Uniqueness

- **Duplicate Threshold**: Hamming distance $\le 4$ on 64-bit dHash.
- **Master Image Pairwise Check**: All $\binom{500}{2} = 124,750$ pairs verified.
- **Exact Duplicates Detected**: 0
- **Near-Duplicates Detected**: 0
- **Validation Warnings**: 10 (informative boundary warnings at distance=3–4 across distinct categories, e.g. bicycle vs locomotive).

---

## 6. Performance & Quality Verification

| Check | Tool / Suite | Result | Metric |
| :--- | :--- | :---: | :--- |
| **Dataset Validator** | `tools/dataset_pipeline/validate_dataset.py` | **PASS** | 500 valid, 0 invalid, 0 duplicate, 500 license verified |
| **Pipeline Tests** | `tools/dataset_pipeline/tests/test_pipeline.py` | **PASS** | 5 passed in 0.52s |
| **Flutter Analysis** | `flutter analyze` | **PASS** | 0 issues |
| **Flutter Test Suite** | `flutter test` | **PASS** | 36 passed, 0 failed |
| **Catalog Load Time** | `ArtworkService.loadCatalog()` | **PASS** | 29 ms (< 500 ms limit) |
| **Release APK Build** | `flutter build apk --release --split-per-abi` | **PASS** | armeabi-v7a (15.9MB), arm64-v8a (18.4MB), x86_64 (19.8MB) |
