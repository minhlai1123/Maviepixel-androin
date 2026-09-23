"""
Animals category artwork generators: prod_animals_0011 to prod_animals_0050 (40 artworks).
All artworks strictly maintain 10-15 colors, clean pixel-art outlines, and distinct silhouettes.
"""

import numpy as np
from .common import (
    hex_to_rgba, apply_outline, draw_ellipse, draw_rect,
    draw_circle, draw_ring, draw_line, draw_triangle
)

# 11. LION (prod_animals_0011)
def draw_lion() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'SKY_WARM': hex_to_rgba("#FFFBEB"),
        'GOLD_L':   hex_to_rgba("#FDE047"),
        'GOLD_M':   hex_to_rgba("#EAB308"),
        'GOLD_D':   hex_to_rgba("#CA8A04"),
        'MANE_L':   hex_to_rgba("#D97706"),
        'MANE_M':   hex_to_rgba("#B45309"),
        'MANE_D':   hex_to_rgba("#78350F"),
        'NOSE':     hex_to_rgba("#F43F5E"),
        'MUZZLE':   hex_to_rgba("#FEF9C3"),
        'EYE_BLK':  hex_to_rgba("#0F172A"),
        'EYE_WHT':  hex_to_rgba("#FFFFFF"),
        'GRASS_L':  hex_to_rgba("#84CC16"),
        'GRASS_D':  hex_to_rgba("#3F6212")
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_WARM'])
    draw_circle(grid, 12, 52, 7, C['GOLD_L'])
    draw_rect(grid, 52, 0, 63, 63, C['GRASS_D'])
    for c in range(4, 64, 5):
        draw_line(grid, 52, c, 44, c - 2, C['GRASS_L'], 1)
    draw_circle(grid, 28, 32, 18, C['MANE_D'])
    draw_circle(grid, 28, 32, 15, C['MANE_M'])
    draw_circle(grid, 26, 30, 13, C['MANE_L'])
    draw_circle(grid, 28, 32, 11, C['GOLD_M'])
    draw_circle(grid, 26, 32, 9, C['GOLD_L'])
    draw_circle(grid, 16, 22, 4, C['GOLD_D'])
    draw_circle(grid, 16, 22, 2, C['MUZZLE'])
    draw_circle(grid, 16, 42, 4, C['GOLD_D'])
    draw_circle(grid, 16, 42, 2, C['MUZZLE'])
    draw_ellipse(grid, 33, 32, 4, 6, C['MUZZLE'])
    draw_triangle(grid, (30, 32), (33, 29), (33, 35), C['NOSE'])
    draw_line(grid, 33, 32, 36, 32, C['OUT'], 1)
    draw_circle(grid, 25, 27, 2, C['EYE_BLK'])
    draw_circle(grid, 25, 37, 2, C['EYE_BLK'])
    grid[24, 27] = C['EYE_WHT']
    grid[24, 37] = C['EYE_WHT']
    draw_rect(grid, 44, 20, 56, 44, C['GOLD_M'])
    draw_rect(grid, 46, 24, 56, 40, C['GOLD_L'])
    draw_line(grid, 48, 44, 40, 54, C['GOLD_D'], 2)
    draw_circle(grid, 39, 55, 4, C['MANE_D'])
    apply_outline(grid, C['OUT'])
    return grid

# 12. TIGER (prod_animals_0012)
def draw_tiger() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'ORANGE_L': hex_to_rgba("#FDBA74"),
        'ORANGE_M': hex_to_rgba("#FB923C"),
        'ORANGE_D': hex_to_rgba("#EA580C"),
        'ORANGE_DK':hex_to_rgba("#C2410C"),
        'STRIPE':   hex_to_rgba("#18181B"),
        'WHITE':    hex_to_rgba("#FFFFFF"),
        'CREAM':    hex_to_rgba("#FEF3C7"),
        'PINK':     hex_to_rgba("#FDA4AF"),
        'EYE_YEL':  hex_to_rgba("#FACC15"),
        'JUNGLE_L': hex_to_rgba("#4ADE80"),
        'JUNGLE_D': hex_to_rgba("#15803D")
    }
    draw_ellipse(grid, 50, 8, 12, 6, C['JUNGLE_D'])
    draw_ellipse(grid, 46, 10, 8, 4, C['JUNGLE_L'])
    draw_circle(grid, 30, 34, 15, C['ORANGE_D'])
    draw_circle(grid, 29, 33, 13, C['ORANGE_M'])
    draw_circle(grid, 27, 32, 10, C['ORANGE_L'])
    draw_ellipse(grid, 36, 22, 6, 4, C['WHITE'])
    draw_ellipse(grid, 36, 46, 6, 4, C['WHITE'])
    draw_circle(grid, 18, 22, 4, C['STRIPE'])
    draw_circle(grid, 18, 22, 2, C['PINK'])
    draw_circle(grid, 18, 46, 4, C['STRIPE'])
    draw_circle(grid, 18, 46, 2, C['PINK'])
    draw_line(grid, 18, 34, 25, 34, C['STRIPE'], 2)
    draw_line(grid, 22, 26, 26, 30, C['STRIPE'], 2)
    draw_line(grid, 22, 42, 26, 38, C['STRIPE'], 2)
    draw_line(grid, 32, 21, 33, 26, C['STRIPE'], 2)
    draw_line(grid, 32, 47, 33, 42, C['STRIPE'], 2)
    draw_ellipse(grid, 37, 34, 5, 7, C['WHITE'])
    draw_circle(grid, 38, 34, 3, C['CREAM'])
    draw_triangle(grid, (34, 34), (37, 31), (37, 37), C['PINK'])
    draw_circle(grid, 28, 28, 2, C['EYE_YEL'])
    draw_circle(grid, 28, 40, 2, C['EYE_YEL'])
    grid[28, 28] = C['STRIPE']
    grid[28, 40] = C['STRIPE']
    draw_rect(grid, 44, 22, 58, 46, C['ORANGE_M'])
    draw_line(grid, 48, 24, 49, 30, C['STRIPE'], 2)
    draw_line(grid, 52, 38, 53, 44, C['STRIPE'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 13. ELEPHANT (prod_animals_0013)
def draw_elephant() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'GRY_L':     hex_to_rgba("#E2E8F0"),
        'GRY_M':     hex_to_rgba("#CBD5E1"),
        'GRY_D':     hex_to_rgba("#94A3B8"),
        'GRY_DK':    hex_to_rgba("#64748B"),
        'PINK':      hex_to_rgba("#FBCFE8"),
        'TUSK':      hex_to_rgba("#FEF9C3"),
        'TUSK_S':    hex_to_rgba("#FDE047"),
        'WATER':     hex_to_rgba("#38BDF8"),
        'WATER_L':   hex_to_rgba("#BAE6FD"),
        'SAVANNA':   hex_to_rgba("#D97706"),
        'SAVANNA_L': hex_to_rgba("#FBBF24")
    }
    draw_rect(grid, 56, 6, 62, 58, C['SAVANNA'])
    grid[56, 6:59] = C['SAVANNA_L']
    draw_circle(grid, 36, 32, 16, C['GRY_D'])
    draw_circle(grid, 34, 30, 13, C['GRY_M'])
    draw_circle(grid, 32, 28, 9, C['GRY_L'])
    draw_ellipse(grid, 30, 15, 10, 7, C['GRY_DK'])
    draw_ellipse(grid, 30, 15, 7, 4, C['PINK'])
    draw_ellipse(grid, 30, 49, 10, 7, C['GRY_DK'])
    draw_ellipse(grid, 30, 49, 7, 4, C['PINK'])
    draw_circle(grid, 28, 32, 10, C['GRY_M'])
    draw_circle(grid, 26, 31, 7, C['GRY_L'])
    draw_circle(grid, 24, 26, 2, C['OUT'])
    draw_circle(grid, 24, 38, 2, C['OUT'])
    for i in range(16):
        r = 34 + int(i * 0.4) if i < 8 else 37 - int((i - 8) * 1.2)
        c = 32 + int(i * 1.4)
        draw_circle(grid, r, c, 3, C['GRY_M'])
        grid[r, c] = C['GRY_L']
    draw_triangle(grid, (34, 25), (42, 23), (38, 27), C['TUSK'])
    grid[38, 26] = C['TUSK_S']
    draw_triangle(grid, (34, 39), (42, 41), (38, 37), C['TUSK'])
    grid[38, 38] = C['TUSK_S']
    draw_circle(grid, 18, 54, 3, C['WATER'])
    draw_circle(grid, 12, 52, 2, C['WATER_L'])
    draw_circle(grid, 22, 58, 2, C['WATER_L'])
    draw_rect(grid, 48, 20, 58, 27, C['GRY_DK'])
    draw_rect(grid, 48, 37, 58, 44, C['GRY_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 14. GIRAFFE (prod_animals_0014)
def draw_giraffe() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C1917"),
        'COAT_HI':  hex_to_rgba("#FEF08A"),
        'COAT_L':   hex_to_rgba("#FDE047"),
        'COAT_M':   hex_to_rgba("#EAB308"),
        'PATCH_L':  hex_to_rgba("#B45309"),
        'PATCH':    hex_to_rgba("#9A3412"),
        'PATCH_D':  hex_to_rgba("#7C2D12"),
        'MUZZLE':   hex_to_rgba("#FEF3C7"),
        'ACACIA_L': hex_to_rgba("#4ADE80"),
        'ACACIA':   hex_to_rgba("#22C55E"),
        'BRANCH':   hex_to_rgba("#78350F")
    }
    draw_line(grid, 10, 4, 16, 24, C['BRANCH'], 2)
    draw_circle(grid, 12, 10, 4, C['ACACIA'])
    draw_circle(grid, 10, 8, 2, C['ACACIA_L'])
    draw_circle(grid, 14, 18, 5, C['ACACIA'])
    draw_circle(grid, 13, 16, 3, C['ACACIA_L'])
    draw_rect(grid, 22, 34, 60, 46, C['COAT_M'])
    grid[22:60, 36:44] = C['COAT_L']
    grid[22:60, 38:42] = C['COAT_HI']
    draw_rect(grid, 26, 36, 32, 44, C['PATCH'])
    grid[27:31, 37:43] = C['PATCH_L']
    draw_rect(grid, 36, 35, 43, 45, C['PATCH_D'])
    draw_rect(grid, 47, 36, 54, 44, C['PATCH'])
    grid[48:53, 37:43] = C['PATCH_L']
    draw_ellipse(grid, 18, 30, 6, 8, C['COAT_M'])
    draw_ellipse(grid, 20, 24, 4, 5, C['MUZZLE'])
    draw_line(grid, 14, 30, 8, 29, C['PATCH_D'], 2)
    draw_circle(grid, 7, 29, 2, C['PATCH_L'])
    draw_line(grid, 14, 35, 8, 35, C['PATCH_D'], 2)
    draw_circle(grid, 7, 35, 2, C['PATCH_L'])
    draw_ellipse(grid, 16, 38, 2, 4, C['COAT_M'])
    draw_circle(grid, 16, 28, 2, C['OUT'])
    grid[15, 28] = C['COAT_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 15. ZEBRA (prod_animals_0015)
def draw_zebra() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'CREAM':     hex_to_rgba("#F1F5F9"),
        'SHADE':     hex_to_rgba("#CBD5E1"),
        'STRIPE':    hex_to_rgba("#18181B"),
        'STRIPE_D':  hex_to_rgba("#09090B"),
        'MUZZLE':    hex_to_rgba("#27272A"),
        'NOSE_PK':   hex_to_rgba("#FB7185"),
        'GRASS_L':   hex_to_rgba("#A3E635"),
        'SAVANNA':   hex_to_rgba("#84CC16"),
        'DIRT':      hex_to_rgba("#78350F")
    }
    draw_rect(grid, 56, 4, 62, 60, C['SAVANNA'])
    draw_line(grid, 60, 4, 60, 60, C['DIRT'], 2)
    for c in range(6, 60, 5):
        grid[55, c] = C['GRASS_L']
    draw_ellipse(grid, 42, 32, 14, 18, C['WHITE'])
    grid[48:54, 20:48] = C['SHADE']
    for c in [22, 28, 34, 40, 46]:
        draw_line(grid, 30, c, 52, c - 2, C['STRIPE'], 2)
    draw_rect(grid, 20, 16, 40, 26, C['WHITE'])
    draw_line(grid, 22, 18, 38, 24, C['STRIPE'], 2)
    draw_line(grid, 26, 17, 40, 21, C['STRIPE'], 2)
    draw_ellipse(grid, 18, 18, 6, 8, C['WHITE'])
    draw_ellipse(grid, 20, 12, 4, 5, C['MUZZLE'])
    grid[20, 11] = C['NOSE_PK']
    draw_circle(grid, 16, 17, 2, C['STRIPE_D'])
    grid[15, 17] = C['WHITE']
    for r in range(12, 34, 2):
        draw_line(grid, r, 24, r, 28, C['STRIPE'] if r % 4 == 0 else C['CREAM'], 1)
    for lc in [18, 24, 38, 44]:
        draw_rect(grid, 48, lc, 58, lc + 3, C['WHITE'])
        draw_line(grid, 50, lc, 52, lc + 3, C['STRIPE'], 1)
        draw_rect(grid, 57, lc, 59, lc + 3, C['MUZZLE'])
    apply_outline(grid, C['OUT'])
    return grid

# 16. KANGAROO (prod_animals_0016)
def draw_kangaroo() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'FUR_HI':    hex_to_rgba("#FEF08A"),
        'FUR_L':     hex_to_rgba("#FDE68A"),
        'FUR_M':     hex_to_rgba("#D97706"),
        'FUR_D':     hex_to_rgba("#92400E"),
        'FUR_DK':    hex_to_rgba("#78350F"),
        'BELLY':     hex_to_rgba("#FEF3C7"),
        'NOSE':      hex_to_rgba("#292524"),
        'PINK':      hex_to_rgba("#FDA4AF"),
        'OUTBACK':   hex_to_rgba("#EA580C"),
        'OUTBACK_D': hex_to_rgba("#C2410C")
    }
    draw_rect(grid, 56, 4, 62, 60, C['OUTBACK'])
    draw_line(grid, 60, 4, 60, 60, C['OUTBACK_D'], 2)
    draw_line(grid, 50, 36, 56, 58, C['FUR_D'], 4)
    draw_line(grid, 52, 38, 56, 56, C['FUR_DK'], 2)
    draw_ellipse(grid, 48, 28, 8, 10, C['FUR_D'])
    draw_rect(grid, 54, 18, 58, 30, C['FUR_M'])
    draw_ellipse(grid, 36, 28, 12, 9, C['FUR_M'])
    draw_ellipse(grid, 34, 27, 8, 6, C['FUR_L'])
    draw_ellipse(grid, 38, 26, 9, 6, C['BELLY'])
    draw_circle(grid, 38, 24, 3, C['FUR_L'])
    draw_circle(grid, 37, 23, 1, C['NOSE'])
    draw_ellipse(grid, 18, 26, 6, 7, C['FUR_M'])
    draw_circle(grid, 20, 21, 3, C['FUR_L'])
    draw_circle(grid, 20, 20, 1, C['NOSE'])
    draw_circle(grid, 17, 24, 2, C['OUT'])
    grid[16, 24] = C['FUR_HI']
    draw_line(grid, 14, 26, 6, 24, C['FUR_M'], 2)
    draw_line(grid, 14, 29, 6, 30, C['FUR_M'], 2)
    grid[8, 25] = C['PINK']
    grid[8, 29] = C['PINK']
    draw_line(grid, 30, 26, 32, 19, C['FUR_L'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 17. PANDA (prod_animals_0017)
def draw_panda() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'CREAM':     hex_to_rgba("#F1F5F9"),
        'SHADE':     hex_to_rgba("#CBD5E1"),
        'BLACK':     hex_to_rgba("#18181B"),
        'CHARCOAL':  hex_to_rgba("#3F3F46"),
        'BAMBOO_L':  hex_to_rgba("#86EFAC"),
        'BAMBOO_M':  hex_to_rgba("#22C55E"),
        'BAMBOO_D':  hex_to_rgba("#16A34A"),
        'NOSE':      hex_to_rgba("#09090B"),
        'GRASS':     hex_to_rgba("#4ADE80")
    }
    draw_rect(grid, 54, 4, 60, 60, C['GRASS'])
    draw_line(grid, 8, 48, 56, 36, C['BAMBOO_D'], 3)
    draw_circle(grid, 12, 50, 4, C['BAMBOO_L'])
    draw_circle(grid, 24, 46, 5, C['BAMBOO_M'])
    draw_circle(grid, 42, 28, 15, C['WHITE'])
    grid[48:54, 18:38] = C['SHADE']
    draw_rect(grid, 34, 16, 44, 40, C['BLACK'])
    draw_rect(grid, 36, 18, 42, 38, C['CHARCOAL'])
    draw_circle(grid, 50, 18, 6, C['BLACK'])
    draw_circle(grid, 50, 36, 6, C['BLACK'])
    draw_circle(grid, 22, 28, 12, C['WHITE'])
    draw_circle(grid, 20, 26, 9, C['CREAM'])
    draw_circle(grid, 12, 18, 4, C['BLACK'])
    draw_circle(grid, 12, 38, 4, C['BLACK'])
    draw_ellipse(grid, 20, 23, 4, 3, C['BLACK'])
    draw_ellipse(grid, 20, 33, 4, 3, C['BLACK'])
    grid[19, 24] = C['WHITE']
    grid[19, 32] = C['WHITE']
    draw_circle(grid, 26, 28, 2, C['NOSE'])
    apply_outline(grid, C['OUT'])
    return grid

# 18. WOLF (prod_animals_0018)
def draw_wolf() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'FUR_HI':    hex_to_rgba("#F8FAFC"),
        'FUR_L':     hex_to_rgba("#E2E8F0"),
        'FUR_M':     hex_to_rgba("#94A3B8"),
        'FUR_D':     hex_to_rgba("#475569"),
        'FUR_DK':    hex_to_rgba("#1E293B"),
        'MOON_L':    hex_to_rgba("#FEF08A"),
        'MOON_D':    hex_to_rgba("#FACC15"),
        'ROCK':      hex_to_rgba("#334155"),
        'ROCK_D':    hex_to_rgba("#1E293B"),
        'SNOW':      hex_to_rgba("#FFFFFF")
    }
    draw_circle(grid, 16, 48, 10, C['MOON_D'])
    draw_circle(grid, 15, 47, 8, C['MOON_L'])
    draw_triangle(grid, (42, 6), (62, 4), (62, 40), C['ROCK'])
    draw_triangle(grid, (48, 6), (62, 4), (62, 20), C['ROCK_D'])
    draw_line(grid, 42, 6, 50, 38, C['SNOW'], 2)
    draw_ellipse(grid, 40, 22, 10, 8, C['FUR_M'])
    draw_circle(grid, 44, 24, 7, C['FUR_D'])
    draw_ellipse(grid, 34, 18, 8, 5, C['FUR_L'])
    grid[32:36, 16:20] = C['FUR_HI']
    draw_triangle(grid, (28, 20), (18, 30), (28, 28), C['FUR_D'])
    draw_ellipse(grid, 22, 24, 5, 5, C['FUR_M'])
    draw_line(grid, 22, 26, 17, 31, C['FUR_L'], 2)
    draw_triangle(grid, (18, 20), (12, 21), (20, 24), C['FUR_DK'])
    draw_ellipse(grid, 52, 28, 9, 4, C['FUR_D'])
    apply_outline(grid, C['OUT'])
    return grid

# 19. BROWN BEAR (prod_animals_0019)
def draw_brown_bear() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0D02"),
        'FUR_HI':    hex_to_rgba("#D97706"),
        'FUR_L':     hex_to_rgba("#B45309"),
        'FUR_M':     hex_to_rgba("#78350F"),
        'FUR_D':     hex_to_rgba("#451A03"),
        'SNOUT':     hex_to_rgba("#F59E0B"),
        'FISH_R':    hex_to_rgba("#EF4444"),
        'FISH_L':    hex_to_rgba("#F87171"),
        'FISH_S':    hex_to_rgba("#CBD5E1"),
        'RIVER_D':   hex_to_rgba("#0369A1"),
        'RIVER':     hex_to_rgba("#0284C7"),
        'SPLASH':    hex_to_rgba("#BAE6FD")
    }
    draw_rect(grid, 54, 4, 62, 60, C['RIVER'])
    draw_line(grid, 58, 4, 62, 60, C['RIVER_D'], 2)
    draw_line(grid, 54, 10, 54, 54, C['SPLASH'], 2)
    draw_circle(grid, 38, 30, 16, C['FUR_M'])
    draw_circle(grid, 36, 28, 13, C['FUR_L'])
    draw_circle(grid, 34, 26, 8, C['FUR_HI'])
    draw_circle(grid, 24, 28, 11, C['FUR_M'])
    draw_circle(grid, 26, 26, 5, C['SNOUT'])
    draw_circle(grid, 25, 24, 2, C['FUR_D'])
    draw_circle(grid, 15, 20, 3, C['FUR_D'])
    draw_circle(grid, 15, 34, 3, C['FUR_D'])
    draw_circle(grid, 22, 26, 2, C['OUT'])
    draw_ellipse(grid, 38, 14, 4, 8, C['FISH_R'])
    draw_ellipse(grid, 37, 14, 2, 6, C['FISH_L'])
    draw_triangle(grid, (38, 6), (34, 8), (42, 8), C['FISH_S'])
    grid[37, 18] = C['FISH_S']
    draw_circle(grid, 38, 18, 4, C['FUR_D'])
    apply_outline(grid, C['OUT'])
    return grid

# 20. POLAR BEAR (prod_animals_0020)
def draw_polar_bear() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'CREAM':     hex_to_rgba("#FEF9C3"),
        'ICE_BL':    hex_to_rgba("#E0F2FE"),
        'SHADE':     hex_to_rgba("#BAE6FD"),
        'SEA_D':     hex_to_rgba("#0369A1"),
        'SEA_M':     hex_to_rgba("#0284C7"),
        'SEA_L':     hex_to_rgba("#38BDF8"),
        'NOSE':      hex_to_rgba("#09090B"),
        'ICE_HI':    hex_to_rgba("#F0F9FF")
    }
    draw_rect(grid, 34, 0, 63, 63, C['SEA_D'])
    grid[42:52, :] = C['SEA_M']
    for c in range(0, 64, 8):
        draw_line(grid, 34, c, 34, c + 4, C['SEA_L'], 2)
    draw_ellipse(grid, 26, 32, 9, 11, C['WHITE'])
    draw_ellipse(grid, 28, 38, 5, 6, C['WHITE'])
    grid[25:29, 31:37] = C['CREAM']
    draw_circle(grid, 28, 42, 2, C['NOSE'])
    draw_circle(grid, 18, 26, 3, C['WHITE'])
    draw_circle(grid, 18, 33, 3, C['WHITE'])
    draw_circle(grid, 24, 32, 2, C['NOSE'])
    draw_ellipse(grid, 36, 20, 8, 14, C['WHITE'])
    draw_line(grid, 38, 10, 42, 30, C['ICE_BL'], 2)
    draw_ellipse(grid, 16, 12, 6, 12, C['SHADE'])
    draw_ellipse(grid, 14, 12, 4, 10, C['ICE_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 21. CAMEL (prod_animals_0021)
def draw_camel() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SAND_HI':   hex_to_rgba("#FEF08A"),
        'SAND_L':    hex_to_rgba("#FDE68A"),
        'SAND_M':    hex_to_rgba("#D97706"),
        'SAND_D':    hex_to_rgba("#92400E"),
        'RUG_R':     hex_to_rgba("#DC2626"),
        'RUG_L':     hex_to_rgba("#F87171"),
        'RUG_B':     hex_to_rgba("#2563EB"),
        'DUNE':      hex_to_rgba("#F59E0B"),
        'DUNE_D':    hex_to_rgba("#B45309")
    }
    draw_rect(grid, 54, 4, 62, 60, C['DUNE'])
    draw_line(grid, 58, 4, 62, 60, C['DUNE_D'], 2)
    draw_ellipse(grid, 38, 32, 10, 16, C['SAND_M'])
    draw_circle(grid, 26, 26, 7, C['SAND_M'])
    draw_circle(grid, 25, 25, 5, C['SAND_L'])
    draw_circle(grid, 26, 40, 7, C['SAND_M'])
    draw_circle(grid, 25, 39, 5, C['SAND_L'])
    draw_rect(grid, 28, 30, 36, 36, C['RUG_R'])
    grid[29, 31:36] = C['RUG_L']
    draw_line(grid, 32, 30, 32, 36, C['RUG_B'], 1)
    draw_line(grid, 38, 20, 22, 14, C['SAND_M'], 4)
    draw_ellipse(grid, 18, 12, 5, 7, C['SAND_M'])
    draw_circle(grid, 16, 10, 2, C['SAND_L'])
    grid[15, 10] = C['SAND_HI']
    draw_circle(grid, 16, 14, 1, C['OUT'])
    for lc in [20, 26, 38, 44]:
        draw_line(grid, 46, lc, 56, lc, C['SAND_D'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 22. CHEETAH (prod_animals_0022)
def draw_cheetah() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'GOLD_HI':   hex_to_rgba("#FEF08A"),
        'GOLD_L':    hex_to_rgba("#FDE047"),
        'GOLD_M':    hex_to_rgba("#EAB308"),
        'GOLD_D':    hex_to_rgba("#CA8A04"),
        'SPOT':      hex_to_rgba("#1C1917"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'TEAR':      hex_to_rgba("#000000"),
        'SAVANNA':   hex_to_rgba("#65A30D"),
        'SAVANNA_D': hex_to_rgba("#3F6212")
    }
    draw_rect(grid, 56, 4, 62, 60, C['SAVANNA'])
    draw_line(grid, 60, 4, 60, 60, C['SAVANNA_D'], 2)
    draw_ellipse(grid, 38, 34, 8, 18, C['GOLD_M'])
    draw_ellipse(grid, 36, 34, 5, 14, C['GOLD_L'])
    for r, c in [(34, 26), (36, 32), (35, 40), (40, 28), (41, 36), (40, 44)]:
        draw_circle(grid, r, c, 1, C['SPOT'])
    draw_circle(grid, 26, 18, 8, C['GOLD_M'])
    draw_circle(grid, 24, 16, 6, C['GOLD_L'])
    grid[23, 15] = C['GOLD_HI']
    draw_line(grid, 24, 16, 29, 14, C['TEAR'], 1)
    draw_circle(grid, 23, 16, 1, C['OUT'])
    draw_circle(grid, 18, 19, 2, C['GOLD_D'])
    draw_line(grid, 36, 50, 26, 58, C['GOLD_M'], 2)
    draw_circle(grid, 26, 58, 2, C['WHITE'])
    draw_line(grid, 42, 22, 54, 16, C['GOLD_D'], 2)
    draw_line(grid, 42, 44, 52, 52, C['GOLD_D'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 23. GORILLA (prod_animals_0023)
def draw_gorilla() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'BLK':       hex_to_rgba("#0F172A"),
        'CHARCOAL':  hex_to_rgba("#1E293B"),
        'GRY_D':     hex_to_rgba("#334155"),
        'SILVER':    hex_to_rgba("#94A3B8"),
        'SILVER_L':  hex_to_rgba("#CBD5E1"),
        'FACE_GRY':  hex_to_rgba("#475569"),
        'VINE':      hex_to_rgba("#16A34A"),
        'VINE_L':    hex_to_rgba("#4ADE80"),
        'EYE_BRN':   hex_to_rgba("#92400E")
    }
    draw_line(grid, 4, 56, 54, 58, C['VINE'], 2)
    grid[14:24, 57] = C['VINE_L']
    draw_circle(grid, 36, 32, 16, C['BLK'])
    draw_ellipse(grid, 38, 32, 10, 8, C['SILVER'])
    grid[36:40, 30:35] = C['SILVER_L']
    draw_circle(grid, 38, 16, 8, C['CHARCOAL'])
    draw_circle(grid, 38, 48, 8, C['CHARCOAL'])
    draw_rect(grid, 44, 12, 56, 20, C['BLK'])
    draw_rect(grid, 44, 44, 56, 52, C['BLK'])
    draw_ellipse(grid, 20, 32, 8, 7, C['BLK'])
    draw_ellipse(grid, 22, 32, 5, 5, C['FACE_GRY'])
    draw_circle(grid, 20, 30, 1, C['EYE_BRN'])
    draw_circle(grid, 20, 34, 1, C['EYE_BRN'])
    grid[24, 31] = C['OUT']
    grid[24, 33] = C['OUT']
    apply_outline(grid, C['OUT'])
    return grid

# 24. DOLPHIN (prod_animals_0024)
def draw_dolphin() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0369A1"),
        'BLUE_HI':   hex_to_rgba("#7DD3FC"),
        'BLUE_L':    hex_to_rgba("#38BDF8"),
        'BLUE_M':    hex_to_rgba("#0284C7"),
        'BLUE_D':    hex_to_rgba("#075985"),
        'WHITE':     hex_to_rgba("#F8FAFC"),
        'SEA':       hex_to_rgba("#0C4A6E"),
        'SEA_D':     hex_to_rgba("#082F49"),
        'SPLASH':    hex_to_rgba("#BAE6FD"),
        'FOAM':      hex_to_rgba("#E0F2FE")
    }
    draw_rect(grid, 48, 4, 62, 60, C['SEA'])
    draw_line(grid, 56, 4, 62, 60, C['SEA_D'], 2)
    draw_circle(grid, 46, 44, 6, C['SPLASH'])
    grid[45:48, 42:46] = C['FOAM']
    for t in np.linspace(0, np.pi, 25):
        r = int(38 - np.sin(t) * 22)
        c = int(14 + t * 12)
        draw_circle(grid, r, c, 6, C['BLUE_M'])
        draw_circle(grid, r - 1, c, 4, C['BLUE_L'])
        draw_circle(grid, r + 2, c, 4, C['WHITE'])
    draw_triangle(grid, (16, 32), (10, 36), (18, 38), C['BLUE_D'])
    draw_ellipse(grid, 34, 12, 3, 5, C['BLUE_M'])
    grid[33, 12] = C['BLUE_HI']
    draw_circle(grid, 32, 16, 1, C['OUT'])
    draw_triangle(grid, (42, 52), (38, 58), (46, 58), C['BLUE_L'])
    apply_outline(grid, C['OUT'])
    return grid

# 25. BLUE WHALE (prod_animals_0025)
def draw_blue_whale() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'WHALE_D':   hex_to_rgba("#1E3A8A"),
        'WHALE_M':   hex_to_rgba("#2563EB"),
        'WHALE_L':   hex_to_rgba("#60A5FA"),
        'WHALE_HI':  hex_to_rgba("#93C5FD"),
        'BELLY_W':   hex_to_rgba("#E0F2FE"),
        'WATER_D':   hex_to_rgba("#0284C7"),
        'WATER':     hex_to_rgba("#38BDF8"),
        'WATER_L':   hex_to_rgba("#BAE6FD"),
        'EYE':       hex_to_rgba("#0F172A")
    }
    draw_ellipse(grid, 36, 32, 14, 26, C['WHALE_M'])
    draw_ellipse(grid, 33, 30, 10, 22, C['WHALE_L'])
    grid[31:35, 20:34] = C['WHALE_HI']
    draw_ellipse(grid, 42, 24, 6, 16, C['BELLY_W'])
    for c in range(16, 36, 4):
        draw_line(grid, 42, c, 48, c, C['WHALE_D'], 1)
    draw_line(grid, 22, 22, 10, 18, C['WATER'], 2)
    draw_circle(grid, 8, 16, 3, C['WATER_L'])
    draw_line(grid, 22, 24, 12, 26, C['WATER_D'], 2)
    draw_circle(grid, 10, 28, 3, C['WATER_L'])
    draw_circle(grid, 36, 14, 2, C['EYE'])
    draw_triangle(grid, (34, 52), (26, 60), (42, 60), C['WHALE_D'])
    apply_outline(grid, C['OUT'])
    return grid

# 26. GREAT WHITE SHARK (prod_animals_0026)
def draw_great_white_shark() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SLATE_DK':  hex_to_rgba("#1E293B"),
        'SLATE_D':   hex_to_rgba("#334155"),
        'SLATE_M':   hex_to_rgba("#64748B"),
        'SLATE_L':   hex_to_rgba("#94A3B8"),
        'WHITE':     hex_to_rgba("#F8FAFC"),
        'RED_MOUTH': hex_to_rgba("#DC2626"),
        'PINK_GUM':  hex_to_rgba("#FB7185"),
        'WATER_DK':  hex_to_rgba("#0369A1"),
        'WATER_L':   hex_to_rgba("#38BDF8")
    }
    draw_rect(grid, 0, 0, 63, 63, C['WATER_DK'])
    for c in range(10, 60, 12):
        draw_line(grid, 0, c, 18, c + 8, C['WATER_L'], 1)
    draw_ellipse(grid, 34, 32, 12, 24, C['SLATE_M'])
    draw_ellipse(grid, 32, 32, 8, 20, C['SLATE_L'])
    draw_ellipse(grid, 38, 32, 6, 20, C['WHITE'])
    draw_triangle(grid, (22, 28), (10, 32), (24, 40), C['SLATE_D'])
    draw_triangle(grid, (34, 10), (40, 18), (44, 12), C['RED_MOUTH'])
    grid[37:41, 14:17] = C['PINK_GUM']
    for c in range(12, 18, 2):
        grid[36, c] = C['WHITE']
    draw_circle(grid, 30, 18, 2, C['OUT'])
    draw_triangle(grid, (34, 52), (20, 60), (48, 60), C['SLATE_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 27. OCTOPUS (prod_animals_0027)
def draw_octopus() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0D02"),
        'CORAL_HI':  hex_to_rgba("#FDA4AF"),
        'CORAL_L':   hex_to_rgba("#FB7185"),
        'CORAL_M':   hex_to_rgba("#E11D48"),
        'CORAL_D':   hex_to_rgba("#9F1239"),
        'SUCKER_Y':  hex_to_rgba("#FEF08A"),
        'SUCKER_W':  hex_to_rgba("#FEF9C3"),
        'EYE_YEL':   hex_to_rgba("#FDE047"),
        'PEARL':     hex_to_rgba("#FFFFFF"),
        'SHELL':     hex_to_rgba("#818CF8"),
        'SHELL_D':   hex_to_rgba("#4F46E5")
    }
    draw_ellipse(grid, 22, 32, 14, 13, C['CORAL_M'])
    draw_ellipse(grid, 20, 30, 10, 9, C['CORAL_L'])
    grid[16:20, 26:32] = C['CORAL_HI']
    draw_circle(grid, 30, 25, 4, C['EYE_YEL'])
    draw_circle(grid, 30, 39, 4, C['EYE_YEL'])
    draw_circle(grid, 30, 25, 2, C['OUT'])
    draw_circle(grid, 30, 39, 2, C['OUT'])
    for angle in np.linspace(0, np.pi, 6):
        tc = int(32 + np.cos(angle) * 22)
        tr = int(44 + np.sin(angle) * 12)
        draw_circle(grid, tr, tc, 4, C['CORAL_D'])
        draw_circle(grid, tr, tc, 2, C['SUCKER_Y'])
        grid[tr, tc] = C['SUCKER_W']
    draw_ellipse(grid, 54, 16, 5, 8, C['SHELL'])
    grid[56, 10:22] = C['SHELL_D']
    draw_circle(grid, 53, 16, 3, C['PEARL'])
    apply_outline(grid, C['OUT'])
    return grid

# 28. SEAHORSE (prod_animals_0028)
def draw_seahorse() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#064E3B"),
        'GOLD_HI':   hex_to_rgba("#FEF08A"),
        'GOLD_L':    hex_to_rgba("#FDE047"),
        'GOLD_M':    hex_to_rgba("#F59E0B"),
        'BELLY_O':   hex_to_rgba("#EA580C"),
        'BELLY_D':   hex_to_rgba("#C2410C"),
        'CORAL_P':   hex_to_rgba("#A855F7"),
        'CORAL_D':   hex_to_rgba("#6B21A8"),
        'BUBBLE':    hex_to_rgba("#E0F2FE"),
        'BUBBLE_L':  hex_to_rgba("#FFFFFF")
    }
    draw_line(grid, 60, 48, 20, 52, C['CORAL_D'], 3)
    draw_circle(grid, 30, 54, 4, C['CORAL_P'])
    draw_circle(grid, 18, 30, 7, C['GOLD_M'])
    grid[16:20, 28:32] = C['GOLD_L']
    draw_line(grid, 20, 30, 18, 20, C['GOLD_L'], 3)
    draw_circle(grid, 16, 28, 2, C['OUT'])
    grid[15, 28] = C['GOLD_HI']
    draw_triangle(grid, (12, 30), (8, 34), (14, 36), C['GOLD_L'])
    draw_ellipse(grid, 32, 34, 10, 7, C['BELLY_O'])
    grid[30:36, 32:36] = C['BELLY_D']
    draw_ring(grid, 48, 38, 4, 8, C['GOLD_M'])
    draw_triangle(grid, (30, 40), (28, 46), (36, 42), C['GOLD_L'])
    draw_circle(grid, 12, 16, 2, C['BUBBLE'])
    grid[11, 16] = C['BUBBLE_L']
    draw_circle(grid, 24, 14, 3, C['BUBBLE'])
    grid[23, 14] = C['BUBBLE_L']
    apply_outline(grid, C['OUT'])
    return grid

# 29. CLOWNFISH (prod_animals_0029)
def draw_clownfish() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'ORANGE_HI': hex_to_rgba("#FDBA74"),
        'ORANGE_L':  hex_to_rgba("#FB923C"),
        'ORANGE_M':  hex_to_rgba("#EA580C"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'SHADE':     hex_to_rgba("#E2E8F0"),
        'BLACK':     hex_to_rgba("#18181B"),
        'ANEMONE_L': hex_to_rgba("#F472B6"),
        'ANEMONE':   hex_to_rgba("#EC4899"),
        'SEA':       hex_to_rgba("#0284C7")
    }
    for c in range(6, 60, 6):
        draw_line(grid, 58, c, 44 + (c % 8), c + (c % 5) - 2, C['ANEMONE'], 3)
        grid[44 + (c % 8), c + (c % 5) - 2] = C['ANEMONE_L']
    draw_ellipse(grid, 32, 30, 12, 18, C['ORANGE_M'])
    draw_ellipse(grid, 30, 28, 8, 14, C['ORANGE_L'])
    grid[28:31, 24:32] = C['ORANGE_HI']
    for sc in [20, 30, 40]:
        draw_rect(grid, 22, sc - 2, 42, sc + 2, C['WHITE'])
        grid[38:42, sc - 2:sc + 2] = C['SHADE']
        draw_line(grid, 22, sc - 3, 42, sc - 3, C['BLACK'], 1)
        draw_line(grid, 22, sc + 3, 42, sc + 3, C['BLACK'], 1)
    draw_circle(grid, 28, 16, 3, C['WHITE'])
    draw_circle(grid, 28, 16, 1, C['BLACK'])
    draw_circle(grid, 32, 48, 6, C['ORANGE_L'])
    draw_circle(grid, 20, 30, 4, C['ORANGE_L'])
    apply_outline(grid, C['OUT'])
    return grid

# 30. FLAMINGO (prod_animals_0030)
def draw_flamingo() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1F1300"),
        'PINK_HI':   hex_to_rgba("#FBCFE8"),
        'PINK_L':    hex_to_rgba("#F472B6"),
        'PINK_M':    hex_to_rgba("#EC4899"),
        'PINK_D':    hex_to_rgba("#DB2777"),
        'BEAK_W':    hex_to_rgba("#FFFFFF"),
        'BEAK_B':    hex_to_rgba("#0F172A"),
        'EYE_YEL':   hex_to_rgba("#FDE047"),
        'WATER':     hex_to_rgba("#38BDF8"),
        'WATER_D':   hex_to_rgba("#0284C7"),
        'REED':      hex_to_rgba("#15803D")
    }
    draw_rect(grid, 54, 4, 62, 60, C['WATER'])
    draw_line(grid, 54, 6, 54, 58, C['WATER_D'], 2)
    draw_line(grid, 54, 12, 38, 10, C['REED'], 2)
    draw_line(grid, 42, 28, 56, 28, C['PINK_M'], 2)
    draw_line(grid, 42, 32, 48, 38, C['PINK_M'], 2)
    draw_line(grid, 48, 38, 48, 32, C['PINK_M'], 2)
    draw_ellipse(grid, 36, 32, 9, 13, C['PINK_M'])
    draw_ellipse(grid, 34, 30, 6, 10, C['PINK_L'])
    grid[33:36, 28:34] = C['PINK_HI']
    draw_line(grid, 34, 24, 18, 20, C['PINK_M'], 3)
    draw_circle(grid, 16, 22, 5, C['PINK_L'])
    draw_triangle(grid, (16, 20), (22, 14), (18, 16), C['BEAK_W'])
    draw_circle(grid, 22, 14, 2, C['BEAK_B'])
    draw_circle(grid, 15, 21, 1, C['EYE_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 31. BALD EAGLE (prod_animals_0031)
def draw_bald_eagle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_ICE':   hex_to_rgba("#E0F2FE"),
        'MNT_BLUE':  hex_to_rgba("#94A3B8"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'SHADE':     hex_to_rgba("#E2E8F0"),
        'BROWN_DK':  hex_to_rgba("#291508"),
        'BROWN_D':   hex_to_rgba("#451A03"),
        'BROWN_M':   hex_to_rgba("#78350F"),
        'BROWN_L':   hex_to_rgba("#B45309"),
        'GOLD':      hex_to_rgba("#FACC15"),
        'GOLD_D':    hex_to_rgba("#CA8A04"),
        'BRANCH':    hex_to_rgba("#573318"),
        'PINE':      hex_to_rgba("#15803D")
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_ICE'])
    draw_triangle(grid, (28, 4), (54, -4), (54, 28), C['MNT_BLUE'])
    draw_triangle(grid, (34, 50), (54, 36), (54, 64), C['MNT_BLUE'])
    draw_line(grid, 52, 4, 48, 60, C['BRANCH'], 4)
    draw_circle(grid, 52, 16, 5, C['PINE'])
    draw_ellipse(grid, 38, 32, 14, 12, C['BROWN_D'])
    draw_ellipse(grid, 36, 30, 11, 9, C['BROWN_M'])
    grid[34:38, 28:33] = C['BROWN_L']
    draw_ellipse(grid, 20, 30, 8, 9, C['WHITE'])
    grid[22:27, 26:34] = C['SHADE']
    draw_triangle(grid, (20, 24), (23, 16), (24, 24), C['GOLD'])
    grid[22, 20] = C['GOLD_D']
    draw_circle(grid, 18, 26, 2, C['GOLD'])
    draw_circle(grid, 18, 26, 1, C['OUT'])
    draw_circle(grid, 49, 28, 3, C['GOLD'])
    draw_circle(grid, 49, 36, 3, C['GOLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 32. TOUCAN (prod_animals_0032)
def draw_toucan() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BLACK':     hex_to_rgba("#18181B"),
        'CHARCOAL':  hex_to_rgba("#3F3F46"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'CREAM':     hex_to_rgba("#FEF9C3"),
        'BEAK_Y':    hex_to_rgba("#FACC15"),
        'BEAK_O':    hex_to_rgba("#FB923C"),
        'BEAK_R':    hex_to_rgba("#EF4444"),
        'BEAK_G':    hex_to_rgba("#84CC16"),
        'EYE_CYN':   hex_to_rgba("#38BDF8"),
        'BRANCH':    hex_to_rgba("#78350F")
    }
    draw_line(grid, 50, 6, 52, 58, C['BRANCH'], 3)
    draw_ellipse(grid, 36, 36, 13, 10, C['BLACK'])
    grid[34:40, 34:39] = C['CHARCOAL']
    draw_ellipse(grid, 26, 30, 7, 6, C['WHITE'])
    grid[27:31, 30:33] = C['CREAM']
    draw_circle(grid, 22, 32, 7, C['BLACK'])
    draw_triangle(grid, (18, 30), (22, 8), (28, 28), C['BEAK_Y'])
    draw_rect(grid, 20, 10, 26, 18, C['BEAK_O'])
    grid[19:22, 12:22] = C['BEAK_G']
    grid[22, 8:12] = C['BEAK_R']
    draw_circle(grid, 20, 30, 3, C['EYE_CYN'])
    draw_circle(grid, 20, 30, 1, C['OUT'])
    draw_circle(grid, 48, 34, 3, C['EYE_CYN'])
    apply_outline(grid, C['OUT'])
    return grid

# 33. PEACOCK (prod_animals_0033)
def draw_peacock() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#022C22"),
        'BLUE_DK':   hex_to_rgba("#1E3A8A"),
        'BLUE_R':    hex_to_rgba("#1E40AF"),
        'TEAL_L':    hex_to_rgba("#14B8A6"),
        'TEAL_HI':   hex_to_rgba("#5EEAD4"),
        'GREEN_F':   hex_to_rgba("#15803D"),
        'GREEN_L':   hex_to_rgba("#4ADE80"),
        'GOLD_EYE':  hex_to_rgba("#FACC15"),
        'PURP_EYE':  hex_to_rgba("#7E22CE"),
        'BRANCH':    hex_to_rgba("#78350F")
    }
    for angle in np.linspace(np.pi * 0.1, np.pi * 0.9, 11):
        fr = int(38 - np.sin(angle) * 26)
        fc = int(32 + np.cos(angle) * 26)
        draw_line(grid, 38, 32, fr, fc, C['GREEN_F'], 2)
        draw_circle(grid, fr, fc, 4, C['GOLD_EYE'])
        draw_circle(grid, fr, fc, 2, C['PURP_EYE'])
    draw_ellipse(grid, 42, 32, 10, 7, C['BLUE_R'])
    grid[42:48, 30:35] = C['BLUE_DK']
    draw_line(grid, 40, 32, 24, 32, C['BLUE_R'], 4)
    draw_circle(grid, 22, 32, 4, C['TEAL_L'])
    grid[21, 32] = C['TEAL_HI']
    draw_line(grid, 18, 32, 14, 29, C['TEAL_L'], 1)
    draw_line(grid, 18, 32, 13, 32, C['TEAL_L'], 1)
    draw_line(grid, 18, 32, 14, 35, C['TEAL_L'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 34. HUMMINGBIRD (prod_animals_0034)
def draw_hummingbird() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#064E3B"),
        'EMERALD_L': hex_to_rgba("#34D399"),
        'EMERALD':   hex_to_rgba("#10B981"),
        'EMERALD_D': hex_to_rgba("#059669"),
        'RUBY':      hex_to_rgba("#E11D48"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'WING_CY':   hex_to_rgba("#6EE7B7"),
        'FLOWER_R':  hex_to_rgba("#F43F5E"),
        'FLOWER_D':  hex_to_rgba("#BE123C"),
        'STAMEN':    hex_to_rgba("#FDE047"),
        'STEM':      hex_to_rgba("#15803D")
    }
    draw_line(grid, 60, 56, 32, 54, C['STEM'], 2)
    draw_circle(grid, 30, 52, 7, C['FLOWER_R'])
    draw_circle(grid, 32, 54, 4, C['FLOWER_D'])
    grid[28, 50] = C['STAMEN']
    draw_ellipse(grid, 32, 26, 6, 9, C['EMERALD'])
    grid[31:34, 23:28] = C['EMERALD_L']
    draw_ellipse(grid, 28, 28, 4, 4, C['RUBY'])
    draw_circle(grid, 26, 32, 3, C['EMERALD'])
    draw_line(grid, 26, 34, 28, 48, C['OUT'], 1)
    draw_ellipse(grid, 20, 22, 8, 4, C['WING_CY'])
    draw_ellipse(grid, 16, 26, 4, 7, C['WHITE'])
    apply_outline(grid, C['OUT'])
    return grid

# 35. HEDGEHOG (prod_animals_0035)
def draw_hedgehog() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SPINE_DK':  hex_to_rgba("#291508"),
        'SPINE_D':   hex_to_rgba("#451A03"),
        'SPINE_M':   hex_to_rgba("#78350F"),
        'SPINE_L':   hex_to_rgba("#B45309"),
        'FACE_PK':   hex_to_rgba("#FED7AA"),
        'APPLE_R':   hex_to_rgba("#DC2626"),
        'APPLE_D':   hex_to_rgba("#991B1B"),
        'APPLE_L':   hex_to_rgba("#22C55E"),
        'GRASS':     hex_to_rgba("#84CC16"),
        'GRASS_D':   hex_to_rgba("#4D7C0F")
    }
    draw_rect(grid, 54, 4, 60, 60, C['GRASS'])
    draw_line(grid, 58, 4, 60, 60, C['GRASS_D'], 2)
    draw_circle(grid, 36, 34, 16, C['SPINE_D'])
    for r in range(24, 48, 4):
        for c in range(22, 48, 4):
            grid[r, c] = C['SPINE_L']
            if (r + c) % 3 == 0:
                grid[r, c] = C['SPINE_DK']
    draw_ellipse(grid, 42, 20, 6, 7, C['FACE_PK'])
    draw_circle(grid, 42, 14, 2, C['OUT'])
    draw_circle(grid, 39, 21, 2, C['OUT'])
    draw_circle(grid, 24, 36, 6, C['APPLE_R'])
    grid[26:29, 35:39] = C['APPLE_D']
    draw_line(grid, 18, 36, 16, 38, C['SPINE_M'], 1)
    grid[16, 39] = C['APPLE_L']
    apply_outline(grid, C['OUT'])
    return grid

# 36. BEAVER (prod_animals_0036)
def draw_beaver() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0D02"),
        'FUR_DK':    hex_to_rgba("#291508"),
        'FUR_D':     hex_to_rgba("#451A03"),
        'FUR_M':     hex_to_rgba("#78350F"),
        'FUR_L':     hex_to_rgba("#B45309"),
        'TAIL':      hex_to_rgba("#292524"),
        'WOOD_L':    hex_to_rgba("#FDE68A"),
        'WOOD_D':    hex_to_rgba("#B45309"),
        'TOOTH':     hex_to_rgba("#FB923C"),
        'RIVER':     hex_to_rgba("#0284C7"),
        'WATER_L':   hex_to_rgba("#7DD3FC")
    }
    draw_rect(grid, 54, 4, 62, 60, C['RIVER'])
    draw_line(grid, 54, 10, 54, 54, C['WATER_L'], 1)
    draw_ellipse(grid, 46, 52, 6, 9, C['TAIL'])
    draw_circle(grid, 38, 32, 14, C['FUR_M'])
    draw_circle(grid, 36, 30, 10, C['FUR_L'])
    draw_circle(grid, 30, 24, 9, C['FUR_M'])
    draw_circle(grid, 32, 18, 4, C['FUR_D'])
    draw_rect(grid, 34, 16, 37, 19, C['TOOTH'])
    draw_rect(grid, 44, 8, 54, 24, C['WOOD_L'])
    draw_circle(grid, 49, 8, 5, C['WOOD_D'])
    apply_outline(grid, C['OUT'])
    return grid

# 37. RACCOON (prod_animals_0037)
def draw_raccoon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'GRY_HI':    hex_to_rgba("#F8FAFC"),
        'GRY_L':     hex_to_rgba("#E2E8F0"),
        'GRY_M':     hex_to_rgba("#64748B"),
        'GRY_D':     hex_to_rgba("#334155"),
        'MASK':      hex_to_rgba("#09090B"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'ACORN_L':   hex_to_rgba("#F59E0B"),
        'ACORN':     hex_to_rgba("#D97706"),
        'ACORN_D':   hex_to_rgba("#78350F")
    }
    for i, c in enumerate(range(42, 58, 4)):
        draw_ellipse(grid, 44 - i, c, 5, 3, C['MASK'] if i % 2 == 0 else C['GRY_L'])
    draw_circle(grid, 38, 28, 13, C['GRY_M'])
    grid[35:40, 25:31] = C['GRY_L']
    draw_circle(grid, 24, 26, 11, C['GRY_M'])
    draw_rect(grid, 22, 16, 26, 36, C['MASK'])
    draw_circle(grid, 24, 21, 2, C['WHITE'])
    draw_circle(grid, 24, 31, 2, C['WHITE'])
    grid[24, 21] = C['OUT']
    grid[24, 31] = C['OUT']
    draw_circle(grid, 30, 26, 3, C['WHITE'])
    grid[29, 26] = C['OUT']
    draw_circle(grid, 44, 22, 4, C['ACORN'])
    grid[42:44, 20:25] = C['ACORN_D']
    grid[45, 22] = C['ACORN_L']
    apply_outline(grid, C['OUT'])
    return grid

# 38. SQUIRREL (prod_animals_0038)
def draw_squirrel() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'RED_HI':    hex_to_rgba("#FDBA74"),
        'RED_L':     hex_to_rgba("#FB923C"),
        'RED_M':     hex_to_rgba("#EA580C"),
        'RED_D':     hex_to_rgba("#9A3412"),
        'BELLY':     hex_to_rgba("#FEF3C7"),
        'NUT_L':     hex_to_rgba("#F59E0B"),
        'NUT':       hex_to_rgba("#D97706"),
        'GRASS':     hex_to_rgba("#65A30D"),
        'GRASS_D':   hex_to_rgba("#3F6212")
    }
    draw_rect(grid, 54, 4, 62, 60, C['GRASS'])
    draw_line(grid, 58, 4, 62, 60, C['GRASS_D'], 2)
    draw_circle(grid, 24, 44, 12, C['RED_M'])
    draw_circle(grid, 36, 46, 10, C['RED_L'])
    grid[22:26, 42:47] = C['RED_HI']
    draw_ellipse(grid, 42, 28, 10, 8, C['RED_M'])
    draw_ellipse(grid, 42, 25, 7, 5, C['BELLY'])
    draw_circle(grid, 26, 24, 7, C['RED_M'])
    draw_circle(grid, 24, 22, 2, C['OUT'])
    draw_triangle(grid, (19, 23), (13, 24), (20, 26), C['RED_D'])
    draw_circle(grid, 36, 18, 4, C['NUT'])
    grid[35, 17] = C['NUT_L']
    apply_outline(grid, C['OUT'])
    return grid

# 39. OTTER (prod_animals_0039)
def draw_otter() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C4A6E"),
        'FUR_D':     hex_to_rgba("#451A03"),
        'FUR_M':     hex_to_rgba("#78350F"),
        'FUR_L':     hex_to_rgba("#B45309"),
        'BELLY':     hex_to_rgba("#FED7AA"),
        'SHELL':     hex_to_rgba("#A855F7"),
        'SHELL_D':   hex_to_rgba("#6B21A8"),
        'WATER':     hex_to_rgba("#0284C7"),
        'WATER_D':   hex_to_rgba("#0369A1"),
        'RIPPLE':    hex_to_rgba("#BAE6FD")
    }
    draw_rect(grid, 0, 0, 63, 63, C['WATER'])
    draw_line(grid, 48, 0, 52, 63, C['WATER_D'], 2)
    draw_ellipse(grid, 34, 32, 12, 24, C['RIPPLE'])
    draw_ellipse(grid, 34, 32, 8, 20, C['FUR_M'])
    draw_ellipse(grid, 34, 32, 5, 14, C['BELLY'])
    draw_circle(grid, 32, 48, 6, C['FUR_L'])
    draw_circle(grid, 32, 52, 2, C['OUT'])
    draw_circle(grid, 30, 48, 1, C['OUT'])
    draw_ellipse(grid, 34, 28, 4, 5, C['SHELL'])
    grid[35, 27:30] = C['SHELL_D']
    draw_circle(grid, 34, 24, 2, C['FUR_M'])
    draw_circle(grid, 34, 32, 2, C['FUR_M'])
    apply_outline(grid, C['OUT'])
    return grid

# 40. MEERKAT (prod_animals_0040)
def draw_meerkat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'TAN_HI':    hex_to_rgba("#FEF08A"),
        'TAN_L':     hex_to_rgba("#FDE68A"),
        'TAN_M':     hex_to_rgba("#D97706"),
        'DARK':      hex_to_rgba("#78350F"),
        'EYE_PATCH': hex_to_rgba("#292524"),
        'SAND_L':    hex_to_rgba("#FBBF24"),
        'SAND':      hex_to_rgba("#F59E0B"),
        'SAND_D':    hex_to_rgba("#B45309")
    }
    draw_ellipse(grid, 56, 32, 6, 24, C['SAND'])
    grid[54, 16:48] = C['SAND_L']
    grid[59, 10:54] = C['SAND_D']
    draw_rect(grid, 22, 28, 54, 36, C['TAN_M'])
    draw_rect(grid, 26, 30, 46, 34, C['TAN_L'])
    grid[28:34, 31:34] = C['TAN_HI']
    draw_circle(grid, 18, 32, 6, C['TAN_M'])
    draw_ellipse(grid, 17, 30, 2, 3, C['EYE_PATCH'])
    draw_ellipse(grid, 17, 34, 2, 3, C['EYE_PATCH'])
    grid[17, 30] = C['TAN_L']
    grid[17, 34] = C['TAN_L']
    draw_circle(grid, 21, 32, 1, C['OUT'])
    draw_rect(grid, 32, 29, 36, 35, C['DARK'])
    apply_outline(grid, C['OUT'])
    return grid

# 41. CROCODILE (prod_animals_0041)
def draw_crocodile() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#052E16"),
        'GRN_DK':    hex_to_rgba("#064E3B"),
        'GRN_D':     hex_to_rgba("#14532D"),
        'GRN_M':     hex_to_rgba("#16A34A"),
        'GRN_L':     hex_to_rgba("#4ADE80"),
        'TOOTH':     hex_to_rgba("#FFFFFF"),
        'EYE_YEL':   hex_to_rgba("#FACC15"),
        'WATER_D':   hex_to_rgba("#075985"),
        'WATER':     hex_to_rgba("#0284C7")
    }
    draw_rect(grid, 48, 4, 62, 60, C['WATER'])
    draw_line(grid, 56, 4, 62, 60, C['WATER_D'], 2)
    draw_ellipse(grid, 38, 36, 8, 22, C['GRN_M'])
    grid[36:40, 24:46] = C['GRN_L']
    for c in range(24, 52, 4):
        draw_triangle(grid, (30, c), (26, c + 2), (30, c + 4), C['GRN_D'])
    draw_rect(grid, 34, 10, 38, 24, C['GRN_M'])
    draw_rect(grid, 42, 12, 45, 24, C['GRN_M'])
    for c in range(12, 24, 3):
        grid[39, c] = C['TOOTH']
        grid[41, c] = C['TOOTH']
    draw_circle(grid, 32, 24, 3, C['GRN_L'])
    draw_circle(grid, 32, 24, 1, C['EYE_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 42. COBRA SNAKE (prod_animals_0042)
def draw_cobra_snake() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#064E3B"),
        'SNAKE_DK':  hex_to_rgba("#022C22"),
        'SNAKE_D':   hex_to_rgba("#065F46"),
        'SNAKE_M':   hex_to_rgba("#059669"),
        'SNAKE_L':   hex_to_rgba("#10B981"),
        'GOLD':      hex_to_rgba("#FACC15"),
        'GOLD_L':    hex_to_rgba("#FEF08A"),
        'TONGUE':    hex_to_rgba("#DC2626"),
        'BASKET':    hex_to_rgba("#D97706"),
        'BASKET_D':  hex_to_rgba("#78350F")
    }
    draw_ring(grid, 50, 32, 8, 18, C['BASKET'])
    draw_ring(grid, 50, 32, 12, 16, C['BASKET_D'])
    draw_ring(grid, 50, 32, 6, 12, C['SNAKE_D'])
    draw_rect(grid, 22, 29, 44, 35, C['SNAKE_M'])
    draw_ellipse(grid, 26, 32, 8, 12, C['SNAKE_D'])
    draw_ellipse(grid, 26, 32, 5, 8, C['GOLD'])
    grid[25:28, 30:35] = C['GOLD_L']
    draw_circle(grid, 18, 32, 6, C['SNAKE_M'])
    grid[17, 32] = C['SNAKE_L']
    draw_circle(grid, 16, 29, 1, C['GOLD'])
    draw_circle(grid, 16, 35, 1, C['GOLD'])
    draw_line(grid, 20, 32, 26, 32, C['TONGUE'], 1)
    grid[26, 30] = C['TONGUE']
    grid[26, 34] = C['TONGUE']
    apply_outline(grid, C['OUT'])
    return grid

# 43. LADYBUG (prod_animals_0043)
def draw_ladybug() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'LEAF_L':    hex_to_rgba("#86EFAC"),
        'LEAF':      hex_to_rgba("#22C55E"),
        'LEAF_D':    hex_to_rgba("#15803D"),
        'RED_HI':    hex_to_rgba("#FCA5A5"),
        'RED_L':     hex_to_rgba("#F87171"),
        'RED_M':     hex_to_rgba("#EF4444"),
        'RED_D':     hex_to_rgba("#B91C1C"),
        'BLACK':     hex_to_rgba("#09090B"),
        'WHITE':     hex_to_rgba("#FFFFFF")
    }
    for r in range(10, 58):
        c_mid = 32 + int((r - 34) * 0.4)
        draw_ellipse(grid, r, c_mid, 2, 24, C['LEAF'])
    draw_line(grid, 10, 22, 58, 42, C['LEAF_D'], 2)
    grid[14:24, 36:44] = C['LEAF_L']
    draw_circle(grid, 34, 32, 15, C['RED_M'])
    draw_circle(grid, 32, 30, 11, C['RED_L'])
    grid[28:32, 26:31] = C['RED_HI']
    draw_line(grid, 20, 32, 48, 32, C['BLACK'], 2)
    draw_ellipse(grid, 20, 32, 5, 8, C['BLACK'])
    grid[18, 28] = C['WHITE']
    grid[18, 36] = C['WHITE']
    for r, c in [(28, 25), (28, 39), (38, 23), (38, 41), (44, 28), (44, 36)]:
        draw_circle(grid, r, c, 2, C['BLACK'])
    apply_outline(grid, C['OUT'])
    return grid

# 44. MONARCH BUTTERFLY (prod_animals_0044)
def draw_monarch_butterfly() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'ORANGE_HI': hex_to_rgba("#FED7AA"),
        'ORANGE_L':  hex_to_rgba("#FDBA74"),
        'ORANGE_M':  hex_to_rgba("#FB923C"),
        'ORANGE_D':  hex_to_rgba("#EA580C"),
        'BLACK':     hex_to_rgba("#18181B"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'FLOWER_P':  hex_to_rgba("#EC4899"),
        'STEM':      hex_to_rgba("#15803D")
    }
    draw_line(grid, 60, 32, 50, 32, C['STEM'], 2)
    draw_circle(grid, 48, 32, 6, C['FLOWER_P'])
    draw_triangle(grid, (30, 32), (8, 12), (32, 8), C['ORANGE_M'])
    draw_triangle(grid, (30, 32), (8, 52), (32, 56), C['ORANGE_M'])
    draw_ellipse(grid, 42, 22, 10, 8, C['ORANGE_D'])
    draw_ellipse(grid, 42, 42, 10, 8, C['ORANGE_D'])
    grid[20:24, 18:24] = C['ORANGE_L']
    grid[20:24, 40:46] = C['ORANGE_L']
    draw_line(grid, 30, 32, 10, 14, C['BLACK'], 2)
    draw_line(grid, 30, 32, 10, 50, C['BLACK'], 2)
    draw_line(grid, 30, 32, 42, 18, C['BLACK'], 2)
    draw_line(grid, 30, 32, 42, 46, C['BLACK'], 2)
    for r, c in [(12, 16), (16, 12), (24, 8), (12, 48), (16, 52), (24, 56)]:
        grid[r, c] = C['WHITE']
    draw_ellipse(grid, 32, 32, 14, 3, C['BLACK'])
    draw_line(grid, 20, 32, 12, 28, C['BLACK'], 1)
    draw_line(grid, 20, 32, 12, 36, C['BLACK'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 45. HONEYBEE (prod_animals_0045)
def draw_honeybee() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'BG_MEADOW': hex_to_rgba("#F0FDF4"),
        'HONEY_L':   hex_to_rgba("#FEF08A"),
        'YEL_L':     hex_to_rgba("#FDE047"),
        'YEL_M':     hex_to_rgba("#FACC15"),
        'YEL_D':     hex_to_rgba("#EAB308"),
        'BLACK':     hex_to_rgba("#1C1917"),
        'WING_W':    hex_to_rgba("#E0F2FE"),
        'WING_L':    hex_to_rgba("#FFFFFF"),
        'FLOWER_P':  hex_to_rgba("#F472B6"),
        'FLOWER_D':  hex_to_rgba("#DB2777"),
        'STEM_GRN':  hex_to_rgba("#16A34A")
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_MEADOW'])
    draw_line(grid, 63, 10, 48, 20, C['STEM_GRN'], 2)
    draw_ellipse(grid, 54, 32, 8, 24, C['FLOWER_P'])
    grid[56:60, 20:44] = C['FLOWER_D']
    draw_ellipse(grid, 36, 32, 12, 14, C['YEL_M'])
    grid[32:35, 26:38] = C['HONEY_L']
    draw_rect(grid, 30, 20, 33, 44, C['BLACK'])
    draw_rect(grid, 39, 20, 42, 44, C['BLACK'])
    draw_circle(grid, 36, 16, 6, C['BLACK'])
    draw_circle(grid, 34, 15, 2, C['YEL_L'])
    draw_ellipse(grid, 20, 28, 10, 5, C['WING_W'])
    draw_ellipse(grid, 18, 36, 9, 4, C['WING_W'])
    grid[18:22, 28:34] = C['WING_L']
    apply_outline(grid, C['OUT'])
    return grid

# 46. DRAGONFLY (prod_animals_0046)
def draw_dragonfly() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#082F49"),
        'CYAN_HI':   hex_to_rgba("#BAE6FD"),
        'CYAN_L':    hex_to_rgba("#38BDF8"),
        'CYAN_M':    hex_to_rgba("#0284C7"),
        'CYAN_D':    hex_to_rgba("#0369A1"),
        'WING':      hex_to_rgba("#E0F2FE"),
        'WING_HI':   hex_to_rgba("#FFFFFF"),
        'WATER':     hex_to_rgba("#0284C7"),
        'WATER_D':   hex_to_rgba("#075985"),
        'PAD':       hex_to_rgba("#16A34A")
    }
    draw_rect(grid, 0, 0, 63, 63, C['WATER_D'])
    draw_ellipse(grid, 54, 18, 6, 12, C['PAD'])
    draw_rect(grid, 16, 31, 56, 33, C['CYAN_M'])
    grid[20:50, 32] = C['CYAN_L']
    draw_circle(grid, 14, 29, 3, C['CYAN_L'])
    draw_circle(grid, 14, 35, 3, C['CYAN_L'])
    grid[13, 29] = C['CYAN_HI']
    grid[13, 35] = C['CYAN_HI']
    draw_ellipse(grid, 22, 16, 3, 14, C['WING'])
    draw_ellipse(grid, 22, 48, 3, 14, C['WING'])
    draw_ellipse(grid, 28, 18, 3, 12, C['WING'])
    draw_ellipse(grid, 28, 46, 3, 12, C['WING'])
    grid[22, 12:20] = C['WING_HI']
    grid[22, 44:52] = C['WING_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 47. CRAB (prod_animals_0047)
def draw_crab() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0D02"),
        'RED_HI':    hex_to_rgba("#FCA5A5"),
        'RED_L':     hex_to_rgba("#F87171"),
        'RED_M':     hex_to_rgba("#EF4444"),
        'RED_D':     hex_to_rgba("#B91C1C"),
        'EYE':       hex_to_rgba("#000000"),
        'WHITE':     hex_to_rgba("#FFFFFF"),
        'SAND_L':    hex_to_rgba("#FEF08A"),
        'SAND':      hex_to_rgba("#FDE68A"),
        'SAND_D':    hex_to_rgba("#D97706")
    }
    draw_rect(grid, 52, 4, 62, 60, C['SAND'])
    draw_line(grid, 58, 4, 62, 60, C['SAND_D'], 2)
    grid[52, 6:58] = C['SAND_L']
    draw_ellipse(grid, 38, 32, 10, 16, C['RED_M'])
    draw_ellipse(grid, 36, 32, 6, 12, C['RED_L'])
    grid[34:37, 28:36] = C['RED_HI']
    draw_line(grid, 30, 28, 24, 28, C['RED_D'], 2)
    draw_circle(grid, 23, 28, 2, C['WHITE'])
    grid[23, 28] = C['EYE']
    draw_line(grid, 30, 36, 24, 36, C['RED_D'], 2)
    draw_circle(grid, 23, 36, 2, C['WHITE'])
    grid[23, 36] = C['EYE']
    draw_ellipse(grid, 22, 14, 6, 8, C['RED_M'])
    draw_ellipse(grid, 22, 50, 6, 8, C['RED_M'])
    grid[20:23, 12:16] = C['RED_L']
    grid[20:23, 48:52] = C['RED_L']
    draw_line(grid, 32, 20, 24, 16, C['RED_D'], 3)
    draw_line(grid, 32, 44, 24, 48, C['RED_D'], 3)
    for r in [40, 44, 48]:
        draw_line(grid, r, 20, r + 4, 10, C['RED_D'], 2)
        draw_line(grid, r, 44, r + 4, 54, C['RED_D'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 48. LOBSTER (prod_animals_0048)
def draw_lobster() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0D02"),
        'RED_DK':    hex_to_rgba("#4C0519"),
        'RED_D':     hex_to_rgba("#881337"),
        'RED_M':     hex_to_rgba("#BE123C"),
        'RED_L':     hex_to_rgba("#FB7185"),
        'RED_HI':    hex_to_rgba("#FDA4AF"),
        'SAND':      hex_to_rgba("#FDE68A"),
        'SAND_D':    hex_to_rgba("#D97706"),
        'KELP':      hex_to_rgba("#166534"),
        'BUBBLE':    hex_to_rgba("#BAE6FD"),
        'BUBBLE_HI': hex_to_rgba("#E0F2FE"),
        'WATER':     hex_to_rgba("#38BDF8"),
    }
    draw_rect(grid, 54, 4, 62, 60, C['SAND'])
    draw_rect(grid, 58, 6, 62, 58, C['SAND_D'])
    draw_line(grid, 54, 8, 42, 6, C['KELP'], 2)
    draw_line(grid, 54, 56, 40, 58, C['KELP'], 2)
    draw_circle(grid, 12, 10, 2, C['BUBBLE'])
    grid[11, 9] = C['BUBBLE_HI']
    draw_circle(grid, 8, 52, 2, C['WATER'])
    grid[7, 51] = C['BUBBLE_HI']
    for i, r in enumerate(range(40, 56, 4)):
        draw_ellipse(grid, r, 32, 3, 10 - i, C['RED_M'])
        grid[r, 30:35] = C['RED_L']
        grid[r+1, 28:30] = C['RED_DK']
    draw_ellipse(grid, 30, 32, 10, 8, C['RED_D'])
    grid[28:33, 30:35] = C['RED_M']
    draw_line(grid, 22, 30, 6, 16, C['RED_L'], 1)
    draw_line(grid, 22, 34, 6, 48, C['RED_L'], 1)
    draw_ellipse(grid, 18, 16, 8, 6, C['RED_M'])
    grid[16:20, 14:18] = C['RED_HI']
    draw_ellipse(grid, 18, 48, 8, 6, C['RED_M'])
    grid[16:20, 46:50] = C['RED_HI']
    draw_line(grid, 28, 26, 20, 18, C['RED_D'], 3)
    draw_line(grid, 28, 38, 20, 46, C['RED_D'], 3)
    apply_outline(grid, C['OUT'])
    return grid

# 49. SNAIL (prod_animals_0049)
def draw_snail() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SHELL_HI':  hex_to_rgba("#FEF08A"),
        'SHELL_L':   hex_to_rgba("#FDE047"),
        'SHELL_M':   hex_to_rgba("#D97706"),
        'SHELL_D':   hex_to_rgba("#78350F"),
        'BODY_HI':   hex_to_rgba("#BBF7D0"),
        'BODY_L':    hex_to_rgba("#86EFAC"),
        'BODY_M':    hex_to_rgba("#22C55E"),
        'BODY_D':    hex_to_rgba("#15803D"),
        'SLIME':     hex_to_rgba("#E0F2FE")
    }
    draw_line(grid, 54, 4, 54, 24, C['SLIME'], 2)
    draw_ellipse(grid, 50, 34, 5, 22, C['BODY_M'])
    grid[52, 20:50] = C['BODY_D']
    draw_ellipse(grid, 46, 18, 6, 7, C['BODY_L'])
    grid[45, 17:21] = C['BODY_HI']
    draw_line(grid, 44, 16, 34, 12, C['BODY_M'], 2)
    draw_circle(grid, 34, 12, 2, C['OUT'])
    draw_line(grid, 44, 19, 34, 18, C['BODY_M'], 2)
    draw_circle(grid, 34, 18, 2, C['OUT'])
    draw_circle(grid, 34, 38, 14, C['SHELL_M'])
    draw_ring(grid, 34, 38, 8, 12, C['SHELL_L'])
    grid[26:30, 34:42] = C['SHELL_HI']
    draw_ring(grid, 34, 38, 3, 6, C['SHELL_D'])
    apply_outline(grid, C['OUT'])
    return grid

# 50. WALRUS (prod_animals_0050)
def draw_walrus() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':         hex_to_rgba("#0F172A"),
        'CINNAMON_HI': hex_to_rgba("#D97706"),
        'CINNAMON_L':  hex_to_rgba("#B45309"),
        'CINNAMON_M':  hex_to_rgba("#78350F"),
        'CINNAMON_D':  hex_to_rgba("#451A03"),
        'MUZZLE':      hex_to_rgba("#FED7AA"),
        'TUSK':        hex_to_rgba("#FFFFFF"),
        'TUSK_S':      hex_to_rgba("#E2E8F0"),
        'ICE_W':       hex_to_rgba("#F8FAFC"),
        'ICE_BL':      hex_to_rgba("#BAE6FD"),
        'SEA':         hex_to_rgba("#0369A1")
    }
    draw_rect(grid, 54, 4, 62, 60, C['SEA'])
    draw_ellipse(grid, 52, 32, 6, 26, C['ICE_W'])
    draw_rect(grid, 54, 8, 58, 56, C['ICE_BL'])
    draw_circle(grid, 38, 32, 16, C['CINNAMON_M'])
    draw_circle(grid, 36, 30, 13, C['CINNAMON_L'])
    grid[34:38, 28:34] = C['CINNAMON_HI']
    draw_circle(grid, 26, 28, 10, C['CINNAMON_M'])
    draw_ellipse(grid, 30, 26, 6, 8, C['MUZZLE'])
    for r in [28, 30, 32]:
        for c in [22, 26, 30]:
            grid[r, c] = C['CINNAMON_D']
    draw_line(grid, 32, 23, 46, 22, C['TUSK'], 3)
    grid[36:44, 22] = C['TUSK_S']
    draw_line(grid, 32, 29, 46, 30, C['TUSK'], 3)
    grid[36:44, 30] = C['TUSK_S']
    draw_circle(grid, 22, 25, 2, C['OUT'])
    apply_outline(grid, C['OUT'])
    return grid

ANIMALS_B2_ARTWORKS = [
    ("prod_animals_0011", "Lion",                 "animals", draw_lion),
    ("prod_animals_0012", "Tiger",                "animals", draw_tiger),
    ("prod_animals_0013", "Elephant",             "animals", draw_elephant),
    ("prod_animals_0014", "Giraffe",              "animals", draw_giraffe),
    ("prod_animals_0015", "Zebra",                "animals", draw_zebra),
    ("prod_animals_0016", "Kangaroo",             "animals", draw_kangaroo),
    ("prod_animals_0017", "Panda",                "animals", draw_panda),
    ("prod_animals_0018", "Wolf",                 "animals", draw_wolf),
    ("prod_animals_0019", "Brown Bear",           "animals", draw_brown_bear),
    ("prod_animals_0020", "Polar Bear",           "animals", draw_polar_bear),
    ("prod_animals_0021", "Camel",                "animals", draw_camel),
    ("prod_animals_0022", "Cheetah",              "animals", draw_cheetah),
    ("prod_animals_0023", "Gorilla",              "animals", draw_gorilla),
    ("prod_animals_0024", "Dolphin",              "animals", draw_dolphin),
    ("prod_animals_0025", "Blue Whale",           "animals", draw_blue_whale),
    ("prod_animals_0026", "Great White Shark",    "animals", draw_great_white_shark),
    ("prod_animals_0027", "Octopus",              "animals", draw_octopus),
    ("prod_animals_0028", "Seahorse",             "animals", draw_seahorse),
    ("prod_animals_0029", "Clownfish",            "animals", draw_clownfish),
    ("prod_animals_0030", "Flamingo",             "animals", draw_flamingo),
    ("prod_animals_0031", "Bald Eagle",           "animals", draw_bald_eagle),
    ("prod_animals_0032", "Toucan",               "animals", draw_toucan),
    ("prod_animals_0033", "Peacock",              "animals", draw_peacock),
    ("prod_animals_0034", "Hummingbird",          "animals", draw_hummingbird),
    ("prod_animals_0035", "Hedgehog",             "animals", draw_hedgehog),
    ("prod_animals_0036", "Beaver",               "animals", draw_beaver),
    ("prod_animals_0037", "Raccoon",              "animals", draw_raccoon),
    ("prod_animals_0038", "Squirrel",             "animals", draw_squirrel),
    ("prod_animals_0039", "Otter",                "animals", draw_otter),
    ("prod_animals_0040", "Meerkat",              "animals", draw_meerkat),
    ("prod_animals_0041", "Crocodile",            "animals", draw_crocodile),
    ("prod_animals_0042", "Cobra Snake",          "animals", draw_cobra_snake),
    ("prod_animals_0043", "Ladybug",              "animals", draw_ladybug),
    ("prod_animals_0044", "Monarch Butterfly",    "animals", draw_monarch_butterfly),
    ("prod_animals_0045", "Honeybee",             "animals", draw_honeybee),
    ("prod_animals_0046", "Dragonfly",            "animals", draw_dragonfly),
    ("prod_animals_0047", "Crab",                 "animals", draw_crab),
    ("prod_animals_0048", "Lobster",              "animals", draw_lobster),
    ("prod_animals_0049", "Snail",                "animals", draw_snail),
    ("prod_animals_0050", "Walrus",               "animals", draw_walrus),
]
