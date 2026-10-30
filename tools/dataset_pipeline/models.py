from dataclasses import dataclass, asdict
from typing import List, Optional, Dict, Any

@dataclass
class ColorEntry:
    id: int
    color: str  # Hex string "#RRGGBB"

@dataclass
class SourceInfo:
    type: str = "original"  # "original", "licensed", "public_domain", "benchmark"
    url: Optional[str] = None
    license: Optional[str] = "CC0 1.0 Universal"
    author: Optional[str] = "MAVIE"
    license_url: Optional[str] = "https://creativecommons.org/publicdomain/zero/1.0/"
    attribution_required: bool = False
    commercial_use_allowed: bool = True
    status: str = "verified"
    source: Optional[str] = "Original Work"

@dataclass
class ArtworkMetadata:
    id: str
    title: str
    category: str
    width: int
    height: int
    colorCount: int
    source: SourceInfo

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "category": self.category,
            "width": self.width,
            "height": self.height,
            "colorCount": self.colorCount,
            "author": self.source.author,
            "license": self.source.license,
            "status": self.source.status,
            "source": asdict(self.source)
        }

@dataclass
class ColoringData:
    id: str
    title: str
    category: str
    width: int
    height: int
    palette: List[ColorEntry]
    pixels: List[List[int]]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "category": self.category,
            "width": self.width,
            "height": self.height,
            "palette": [asdict(c) for c in self.palette],
            "pixels": self.pixels
        }

@dataclass
class CatalogItem:
    id: str
    title: str
    category: str
    width: int
    height: int
    colorCount: int
    preview: str
    data: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
