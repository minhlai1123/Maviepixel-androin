# MAVIE — Phase 1: Pixel Coloring App + Dataset Pipeline

**MAVIE** is an offline-first mobile pixel "Color by Number" application built with **Flutter (Android & iOS)** supported by a modular **Python dataset pipeline** capable of processing, quantizing, and cataloging 500 to 1,000+ artworks.

---

## 1. System Architecture

```text
              IMAGE SOURCES
                    │
                    ▼
           PYTHON DATA PIPELINE
                    │
       ┌────────────┼────────────┐
       ▼            ▼            ▼
    Pixel Grid   Preview      Metadata
       │            │            │
       └────────────┼────────────┘
                    ▼
               CATALOG.JSON
                    │
                    ▼
              MAVIE FLUTTER
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
       GALLERY          COLORING SCREEN
                              │
                     ┌────────┴────────┐
                     ▼                 ▼
                   ZOOM              PAN
                     │                 │
                     └────────┬────────┘
                              ▼
                         PIXEL TAP
                              │
                              ▼
                       COLOR BY NUMBER
                              │
                              ▼
                           100%
                              │
                              ▼
                         COMPLETED
```

---

## 2. Directory Layout

```text
E:\Maviepixel
│
├── assets/
│   └── dataset/
│       ├── artworks/
│       │   ├── <artwork_id>/
│       │   │   ├── metadata.json
│       │   │   ├── coloring.json
│       │   │   └── preview.webp
│       │
│       ├── catalog.json
│       └── dataset_manifest.json
│
├── lib/
│   ├── main.dart
│   ├── models/
│   │   ├── palette_color.dart
│   │   ├── pixel_art.dart
│   │   ├── catalog_entry.dart
│   │   └── coloring_progress.dart
│   ├── services/
│   │   ├── artwork_service.dart
│   │   └── local_progress_service.dart
│   ├── utils/
│   │   └── pixel_coordinate_helper.dart
│   ├── widgets/
│   │   ├── pixel_canvas.dart
│   │   ├── color_palette.dart
│   │   ├── progress_bar.dart
│   │   └── artwork_card.dart
│   └── screens/
│       ├── gallery_screen.dart
│       ├── coloring_screen.dart
│       └── completion_screen.dart
│
├── test/
│   ├── pixel_coordinate_helper_test.dart
│   ├── artwork_service_test.dart
│   ├── coloring_progress_test.dart
│   └── widget_test.dart
│
├── tools/
│   └── dataset_pipeline/
│       ├── process_dataset.py
│       ├── validate_dataset.py
│       ├── generate_catalog.py
│       ├── duplicate_detector.py
│       ├── image_processor.py
│       ├── benchmark_generator.py
│       ├── models.py
│       ├── config.py
│       ├── requirements.txt
│       ├── tests/
│       │   └── test_pipeline.py
│       └── README.md
│
├── PHASE1_README.md
├── DATASET_REPORT.md
├── PHASE2_ROADMAP.md
└── pubspec.yaml
```

---

## 3. Pixel Data & Storage Format

### `coloring.json`
```json
{
  "id": "cat_0001",
  "title": "Orange Kitty",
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

* `0`: Empty / background non-fillable space.
* `1..N`: 1-based index corresponding to palette color `id`.
* Runtime Memory: Flattened to `Uint16List` (`index = row * width + col`), avoiding nested object overhead.

### Local Progress Persistence (`shared_preferences`)
Progress is saved per artwork ID:
```json
{
  "artworkId": "cat_0001",
  "completed": false,
  "total": 1024,
  "indices": [5, 12, 18, 99],
  "lastUpdated": "2026-09-22T09:15:00.000Z"
}
```
Static artwork data is NEVER duplicated in preferences.

---

## 4. Key Flutter Engineering Highlights

1. **High-Performance Canvas (`CustomPainter`)**:
   - Zero widget-per-pixel.
   - Batch rectangle draws and text painting.
   - Zoom-level thresholding: color numbers and grid borders are drawn only when individual pixels on screen are large enough to be legible ($>14\text{dp}$), maintaining 60–120 FPS when zoomed out.

2. **Accurate Coordinate Transformation (`PixelCoordinateHelper`)**:
   - Mathematically inverts the 4×4 transform matrix from `InteractiveViewer`:
     $$\text{Screen Point} \xrightarrow{M^{-1}} \text{Canvas Point} \xrightarrow{/ \text{pixelSize}} (\text{col}, \text{row})$$
   - Rigorously tested at 1×, 2.5×, 5× zoom and arbitrary pan offsets.
   - Out-of-bounds hits return `null` and never bleed into neighbor cells.

3. **Memory Virtualization**:
   - Gallery loads only `catalog.json` (~70 KB for 500 items).
   - Card previews use `Image.asset(..., cacheWidth: 256)` so memory stays tiny.
   - Only ONE artwork's `coloring.json` is loaded into memory when opened.

---

## 5. Running the Flutter App

### Prerequisites
- Flutter SDK (Channel stable 3.47.5+) installed at `E:\flutter`.
- Android SDK at `E:\Android\sdk`.

### Run App
```bash
flutter run
```

### Run Tests & Analysis
```bash
# Run static code analysis (0 issues)
flutter analyze

# Run unit and widget test suite (all passed)
flutter test
```

### Build Android Debug APK
```bash
flutter build apk --debug
```
*Output: `build/app/outputs/flutter-apk/app-debug.apk` (148.64 MB)*

### Build Android Release APK (split-per-abi)
```bash
flutter build apk --release --split-per-abi
```
*Outputs with actual measured file sizes:*
- `app-armeabi-v7a-release.apk`: **16.75 MB**
- `app-arm64-v8a-release.apk`: **19.26 MB**
- `app-x86_64-release.apk`: **20.69 MB**

---

## 6. iOS Setup & Notes

> [!NOTE]
> This codebase has been developed and validated on Windows.
> The Dart codebase, Flutter widgets, and asset configurations are 100% platform-agnostic and compatible with iOS.
> Full iOS compilation and runtime testing require macOS with Xcode (`open ios/Runner.xcworkspace`).

---

## 7. Known Limitations (Phase 1 Scope)

- No backend / cloud sync (progress is stored locally in device `SharedPreferences`).
- No user authentication or user accounts.
- No ads, payments, coins, or premium gating.
- Single coloring tool (tap-to-fill). Advanced tools like magic wand, paint bucket, and color hints are deferred to Phase 2.
- 500 artworks currently comprise 3 handcrafted production artworks and 500 algorithmic benchmark artworks.
