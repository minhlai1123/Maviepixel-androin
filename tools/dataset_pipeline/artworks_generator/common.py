"""
Common drawing utilities and primitives for MAVIE Pixel Artworks.
Ensures crisp, noise-free 64x64 pixel matrices with 10-16 colors.
"""

import numpy as np
from typing import Tuple, Dict

def hex_to_rgba(hex_str: str, alpha: int = 255) -> Tuple[int, int, int, int]:
    h = hex_str.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)

def apply_outline(grid: np.ndarray, outline_color: Tuple[int, int, int, int]) -> None:
    """Applies a clean 1-pixel dark outline around all non-transparent areas."""
    h, w, _ = grid.shape
    mask = np.zeros((h, w), dtype=bool)
    for r in range(h):
        for c in range(w):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= h or nc < 0 or nc >= w or grid[nr, nc, 3] == 0:
                        mask[r, c] = True
                        break
    grid[mask] = outline_color

def draw_ellipse(grid: np.ndarray, cr: float, cc: float, rr: float, rc: float, color: Tuple[int, int, int, int]) -> None:
    h, w, _ = grid.shape
    r_min = max(0, int(cr - rr - 1))
    r_max = min(h, int(cr + rr + 2))
    c_min = max(0, int(cc - rc - 1))
    c_max = min(w, int(cc + rc + 2))
    for r in range(r_min, r_max):
        for c in range(c_min, c_max):
            if ((r - cr) / rr)**2 + ((c - cc) / rc)**2 <= 1.0:
                grid[r, c] = color

def draw_circle(grid: np.ndarray, cr: float, cc: float, radius: float, color: Tuple[int, int, int, int]) -> None:
    draw_ellipse(grid, cr, cc, radius, radius, color)

def draw_ring(grid: np.ndarray, cr: float, cc: float, r_in: float, r_out: float, color: Tuple[int, int, int, int]) -> None:
    h, w, _ = grid.shape
    r_min = max(0, int(cr - r_out - 1))
    r_max = min(h, int(cr + r_out + 2))
    c_min = max(0, int(cc - r_out - 1))
    c_max = min(w, int(cc + r_out + 2))
    for r in range(r_min, r_max):
        for c in range(c_min, c_max):
            d2 = (r - cr)**2 + (c - cc)**2
            if r_in**2 <= d2 <= r_out**2:
                grid[r, c] = color

def draw_line(grid: np.ndarray, r1: float, c1: float, r2: float, c2: float, color: Tuple[int, int, int, int], thickness: int = 1) -> None:
    h, w, _ = grid.shape
    num = max(int(abs(r2 - r1)), int(abs(c2 - c1))) * 2 + 1
    if num <= 0:
        return
    rs = np.linspace(r1, r2, num)
    cs = np.linspace(c1, c2, num)
    half = thickness // 2
    for r, c in zip(rs, cs):
        ir, ic = int(round(r)), int(round(c))
        for dr in range(-half, half + 1):
            for dc in range(-half, half + 1):
                nr, nc = ir + dr, ic + dc
                if 0 <= nr < h and 0 <= nc < w:
                    grid[nr, nc] = color

def draw_triangle(grid: np.ndarray, p1: Tuple[int, int], p2: Tuple[int, int], p3: Tuple[int, int], color: Tuple[int, int, int, int]) -> None:
    h, w, _ = grid.shape
    (r1, c1), (r2, c2), (r3, c3) = p1, p2, p3
    rmin, rmax = max(0, min(r1, r2, r3)), min(h, max(r1, r2, r3) + 1)
    cmin, cmax = max(0, min(c1, c2, c3)), min(w, max(c1, c2, c3) + 1)
    denom = (c2 - c3) * (r1 - r3) + (r3 - r2) * (c1 - c3)
    if denom == 0:
        return
    for r in range(rmin, rmax):
        for c in range(cmin, cmax):
            w1 = ((c2 - c3) * (r - r3) + (r3 - r2) * (c - c3)) / denom
            w2 = ((c3 - c1) * (r - r3) + (r1 - r3) * (c - c3)) / denom
            w3 = 1.0 - w1 - w2
            if w1 >= 0 and w2 >= 0 and w3 >= 0:
                grid[r, c] = color

def draw_rect(grid: np.ndarray, r1: int, c1: int, r2: int, c2: int, color: Tuple[int, int, int, int]) -> None:
    h, w, _ = grid.shape
    r_start = max(0, min(r1, r2))
    r_end = min(h, max(r1, r2) + 1)
    c_start = max(0, min(c1, c2))
    c_end = min(w, max(c1, c2) + 1)
    grid[r_start:r_end, c_start:c_end] = color


def create_meta(title: str, category: str) -> dict:
    return {
        "title": title,
        "category": category,
        "author": "MAVIE",
        "source": "Original Work",
        "source_url": "",
        "license": "CC0 1.0 Universal",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "attribution_required": False,
        "commercial_use_allowed": True,
        "status": "verified"
    }
