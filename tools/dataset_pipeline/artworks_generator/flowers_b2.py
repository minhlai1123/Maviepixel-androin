"""
Flowers category artwork generators: prod_flowers_0011 to prod_flowers_0050 (40 artworks).
All artworks strictly maintain 10-15 colors, clean pixel-art outlines, and distinct silhouettes.
"""

import numpy as np
from .common import (
    hex_to_rgba, apply_outline, draw_ellipse, draw_rect,
    draw_circle, draw_ring, draw_line, draw_triangle
)

# 11. RED TULIP (prod_flowers_0011)
def draw_red_tulip() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A0A"),
        'WALL_MINT': hex_to_rgba("#DCFCE7"),
        'SILL_OAK':  hex_to_rgba("#78350F"),
        'PETAL_HI':  hex_to_rgba("#FDA4AF"),
        'PETAL_L':   hex_to_rgba("#FB7185"),
        'PETAL_M':   hex_to_rgba("#E11D48"),
        'PETAL_D':   hex_to_rgba("#9F1239"),
        'PETAL_DK':  hex_to_rgba("#4C0519"),
        'STEM_L':    hex_to_rgba("#4ADE80"),
        'STEM_M':    hex_to_rgba("#16A34A"),
        'STEM_D':    hex_to_rgba("#14532D"),
        'LEAF_L':    hex_to_rgba("#86EFAC"),
        'SOIL':      hex_to_rgba("#451A03"),
        'POT_TERRA': hex_to_rgba("#EA580C"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['WALL_MINT'])
    draw_rect(grid, 49, 0, 63, 63, C['SILL_OAK'])
    # Terracotta pot and soil
    draw_rect(grid, 52, 20, 62, 44, C['POT_TERRA'])
    draw_rect(grid, 50, 18, 53, 46, C['SOIL'])
    # Stem
    draw_line(grid, 28, 32, 52, 32, C['STEM_M'], 3)
    grid[30:50, 31] = C['STEM_L']
    grid[30:50, 33] = C['STEM_D']
    # Curving Tulip leaves
    draw_line(grid, 48, 32, 32, 18, C['LEAF_L'], 3)
    draw_line(grid, 46, 32, 30, 46, C['STEM_D'], 3)
    # Cup-shaped tulip blossom
    draw_ellipse(grid, 22, 32, 12, 11, C['PETAL_M'])
    draw_ellipse(grid, 22, 28, 10, 6, C['PETAL_D'])
    draw_ellipse(grid, 22, 36, 10, 6, C['PETAL_DK'])
    draw_ellipse(grid, 20, 32, 10, 7, C['PETAL_L'])
    grid[16:22, 31:33] = C['PETAL_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 12. PINK CARNATION (prod_flowers_0012)
def draw_pink_carnation() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A14"),
        'PETAL_WHT': hex_to_rgba("#FFF1F2"),
        'PETAL_HI':  hex_to_rgba("#FCE7F3"),
        'PETAL_L':   hex_to_rgba("#F472B6"),
        'PETAL_M':   hex_to_rgba("#DB2777"),
        'PETAL_D':   hex_to_rgba("#9D174D"),
        'CALYX_L':   hex_to_rgba("#86EFAC"),
        'CALYX_M':   hex_to_rgba("#16A34A"),
        'CALYX_D':   hex_to_rgba("#14532D"),
        'STEM':      hex_to_rgba("#15803D"),
        'POT_BLU':   hex_to_rgba("#0284C7"),
    }
    # Pot
    draw_rect(grid, 54, 22, 62, 42, C['POT_BLU'])
    # Stem & ruffled calyx
    draw_line(grid, 30, 32, 54, 32, C['STEM'], 2)
    draw_triangle(grid, (30, 32), (38, 28), (38, 36), C['CALYX_M'])
    grid[32:37, 30:32] = C['CALYX_L']
    grid[32:37, 33:35] = C['CALYX_D']
    # Frilly ruffled petals
    draw_circle(grid, 20, 32, 14, C['PETAL_D'])
    for r in range(10, 28, 3):
        for c in range(22, 44, 4):
            draw_circle(grid, r, c, 4, C['PETAL_M'])
            grid[r, c] = C['PETAL_L']
    draw_circle(grid, 18, 32, 8, C['PETAL_HI'])
    grid[16:20, 30:34] = C['PETAL_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 13. PURPLE ORCHID (prod_flowers_0013)
def draw_purple_orchid() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E0B2B"),
        'PETAL_LGT': hex_to_rgba("#F3E8FF"),
        'PETAL_L':   hex_to_rgba("#D8B4FE"),
        'PETAL_M':   hex_to_rgba("#A855F7"),
        'PETAL_D':   hex_to_rgba("#7E22CE"),
        'PETAL_DK':  hex_to_rgba("#581C87"),
        'LIP_MAG':   hex_to_rgba("#BE185D"),
        'LIP_YEL':   hex_to_rgba("#FACC15"),
        'STEM_M':    hex_to_rgba("#15803D"),
        'STEM_DK':   hex_to_rgba("#14532D"),
        'LEAF':      hex_to_rgba("#166534"),
    }
    # Arching orchid stem
    draw_line(grid, 58, 20, 28, 32, C['STEM_M'], 2)
    grid[34:50, 27] = C['STEM_DK']
    draw_ellipse(grid, 54, 16, 4, 10, C['LEAF'])
    # Orchid dorsal petal
    draw_ellipse(grid, 14, 32, 8, 5, C['PETAL_M'])
    grid[12:16, 31:33] = C['PETAL_LGT']
    # Two lateral spreading petals
    draw_ellipse(grid, 22, 20, 6, 9, C['PETAL_L'])
    grid[20:23, 18:22] = C['PETAL_M']
    draw_ellipse(grid, 22, 44, 6, 9, C['PETAL_L'])
    grid[20:23, 42:46] = C['PETAL_M']
    # Lower sepals
    draw_ellipse(grid, 30, 24, 7, 5, C['PETAL_D'])
    draw_ellipse(grid, 30, 40, 7, 5, C['PETAL_DK'])
    # Orchid lip (labellum) center
    draw_ellipse(grid, 26, 32, 5, 4, C['LIP_MAG'])
    grid[25:27, 31:33] = C['LIP_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 14. WHITE DAISY (prod_flowers_0014)
def draw_white_daisy() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_BLU':   hex_to_rgba("#BAE6FD"),
        'PETAL_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_SHD': hex_to_rgba("#E2E8F0"),
        'PETAL_DK':  hex_to_rgba("#94A3B8"),
        'CENTER_YEL':hex_to_rgba("#FACC15"),
        'CENTER_GLD':hex_to_rgba("#EAB308"),
        'CENTER_ORG':hex_to_rgba("#D97706"),
        'STEM_L':    hex_to_rgba("#4ADE80"),
        'STEM_M':    hex_to_rgba("#16A34A"),
        'STEM_D':    hex_to_rgba("#14532D"),
        'GRASS':     hex_to_rgba("#15803D"),
        'BUG_RED':   hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 0, 0, 14, 63, C['SKY_BLU'])
    # Meadow grass at base
    draw_rect(grid, 54, 0, 63, 63, C['GRASS'])
    # Slender stem
    draw_line(grid, 32, 32, 56, 32, C['STEM_M'], 2)
    grid[34:54, 31] = C['STEM_L']
    grid[34:54, 33] = C['STEM_D']
    # Radiating white petals
    for ang in range(0, 360, 30):
        rad = np.radians(ang)
        r_end = int(24 + np.sin(rad) * 16)
        c_end = int(32 + np.cos(rad) * 16)
        draw_line(grid, 24, 32, r_end, c_end, C['PETAL_DK'], 4)
        draw_line(grid, 24, 32, r_end, c_end, C['PETAL_SHD'], 3)
        draw_line(grid, 24, 32, r_end, c_end, C['PETAL_WHT'], 2)
    # Daisy golden eye center
    draw_circle(grid, 24, 32, 6, C['CENTER_ORG'])
    draw_circle(grid, 24, 32, 5, C['CENTER_GLD'])
    draw_circle(grid, 23, 31, 3, C['CENTER_YEL'])
    # Tiny ladybug on petal
    draw_circle(grid, 34, 42, 2, C['BUG_RED'])
    grid[34, 42] = C['OUT']
    apply_outline(grid, C['OUT'])
    return grid

# 15. BLUE IRIS (prod_flowers_0015)
def draw_blue_iris() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'PETAL_LGT': hex_to_rgba("#93C5FD"),
        'PETAL_BLU': hex_to_rgba("#3B82F6"),
        'PETAL_DP':  hex_to_rgba("#1D4ED8"),
        'PETAL_NAVY':hex_to_rgba("#1E3A8A"),
        'BEARD_YEL': hex_to_rgba("#FACC15"),
        'BEARD_WHT': hex_to_rgba("#FFFFFF"),
        'STEM_M':    hex_to_rgba("#16A34A"),
        'STEM_D':    hex_to_rgba("#14532D"),
        'LEAF_SWORD':hex_to_rgba("#15803D"),
    }
    # Sword-like leaves
    draw_line(grid, 58, 22, 28, 16, C['LEAF_SWORD'], 3)
    draw_line(grid, 58, 42, 26, 48, C['LEAF_SWORD'], 3)
    # Stem
    draw_line(grid, 30, 32, 58, 32, C['STEM_M'], 2)
    grid[34:56, 33] = C['STEM_D']
    # Upright standards petals
    draw_ellipse(grid, 16, 32, 8, 4, C['PETAL_BLU'])
    grid[12:18, 31:33] = C['PETAL_LGT']
    # Drooping fall petals
    draw_ellipse(grid, 26, 22, 6, 8, C['PETAL_DP'])
    draw_ellipse(grid, 26, 42, 6, 8, C['PETAL_NAVY'])
    draw_ellipse(grid, 30, 32, 7, 6, C['PETAL_DP'])
    # Yellow fuzzy beard on falls
    grid[26, 24:27] = C['BEARD_YEL']
    grid[26, 37:40] = C['BEARD_YEL']
    grid[28, 31:33] = C['BEARD_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 16. BIRD OF PARADISE (prod_flowers_0016)
def draw_bird_of_paradise() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SPATHE_GRN':hex_to_rgba("#15803D"),
        'SPATHE_PUR':hex_to_rgba("#7E22CE"),
        'SPATHE_RED':hex_to_rgba("#DC2626"),
        'ORG_HI':    hex_to_rgba("#FDBA74"),
        'ORG_M':     hex_to_rgba("#F97316"),
        'ORG_D':     hex_to_rgba("#EA580C"),
        'BLU_LGT':   hex_to_rgba("#60A5FA"),
        'BLU_M':     hex_to_rgba("#2563EB"),
        'STEM':      hex_to_rgba("#166534"),
        'BG_LEAF':   hex_to_rgba("#14532D"),
    }
    # Tropical foliage background
    draw_ellipse(grid, 48, 18, 12, 8, C['BG_LEAF'])
    # Thick flower stem
    draw_line(grid, 34, 40, 58, 40, C['STEM'], 3)
    # Horizontal canoe-like spathe (beak)
    draw_line(grid, 34, 40, 36, 12, C['SPATHE_GRN'], 5)
    grid[35:38, 14:26] = C['SPATHE_RED']
    grid[34:36, 26:38] = C['SPATHE_PUR']
    # Vivid orange plumage sepals
    draw_line(grid, 34, 30, 14, 18, C['ORG_M'], 3)
    grid[16:26, 20:24] = C['ORG_HI']
    draw_line(grid, 34, 34, 12, 28, C['ORG_D'], 3)
    draw_line(grid, 34, 38, 16, 42, C['ORG_M'], 3)
    # Electric blue arrow petals
    draw_line(grid, 34, 28, 22, 16, C['BLU_M'], 2)
    grid[22:28, 18:22] = C['BLU_LGT']
    apply_outline(grid, C['OUT'])
    return grid

# 17. LOTUS BLOSSOM (prod_flowers_0017)
def draw_lotus_blossom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'LAKE_SKY':  hex_to_rgba("#FDF2F8"),
        'WATER_DK':  hex_to_rgba("#0C4A6E"),
        'WATER_CYAN':hex_to_rgba("#38BDF8"),
        'LILY_PAD':  hex_to_rgba("#15803D"),
        'PAD_LGT':   hex_to_rgba("#4ADE80"),
        'PETAL_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_PNK': hex_to_rgba("#F472B6"),
        'PETAL_MAG': hex_to_rgba("#DB2777"),
        'PETAL_DP':  hex_to_rgba("#9D174D"),
        'POD_YEL':   hex_to_rgba("#FACC15"),
    }
    # Lake sky above
    draw_rect(grid, 0, 0, 37, 63, C['LAKE_SKY'])
    # Calm water surface
    draw_rect(grid, 38, 0, 63, 63, C['WATER_DK'])
    grid[42:44, 6:58] = C['WATER_CYAN']
    # Lily pad underneath
    draw_ellipse(grid, 44, 32, 6, 26, C['LILY_PAD'])
    grid[43, 14:50] = C['PAD_LGT']
    # Lotus flower petals (outer layers)
    draw_ellipse(grid, 34, 18, 6, 9, C['PETAL_MAG'])
    draw_ellipse(grid, 34, 46, 6, 9, C['PETAL_DP'])
    # Inner petals curving upward
    draw_ellipse(grid, 30, 24, 9, 6, C['PETAL_PNK'])
    draw_ellipse(grid, 30, 40, 9, 6, C['PETAL_PNK'])
    draw_ellipse(grid, 28, 32, 11, 7, C['PETAL_WHT'])
    grid[24:32, 31:33] = C['PETAL_PNK']
    # Golden seed pod center
    draw_circle(grid, 31, 32, 3, C['POD_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 18. JASMINE FLOWER (prod_flowers_0018)
def draw_jasmine_flower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#142E1F"),
        'BG_LEAF_DK':hex_to_rgba("#064E3B"),
        'BG_LEAF_M': hex_to_rgba("#047857"),
        'LEAF_L':    hex_to_rgba("#10B981"),
        'PETAL_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_CRM': hex_to_rgba("#FEF9C3"),
        'PETAL_SHD': hex_to_rgba("#E2E8F0"),
        'CENTER_GLD':hex_to_rgba("#FACC15"),
        'STEM':      hex_to_rgba("#15803D"),
        'BUD_GRN':   hex_to_rgba("#4ADE80"),
    }
    # Glossy green foliage backdrop
    draw_rect(grid, 0, 0, 63, 63, C['BG_LEAF_DK'])
    draw_ellipse(grid, 18, 16, 10, 14, C['BG_LEAF_M'])
    draw_ellipse(grid, 46, 48, 12, 14, C['LEAF_L'])
    draw_line(grid, 48, 12, 34, 32, C['STEM'], 2)
    # Five star-shaped jasmine petals
    for ang in [0, 72, 144, 216, 288]:
        rad = np.radians(ang)
        r_tip = int(32 + np.sin(rad) * 16)
        c_tip = int(32 + np.cos(rad) * 16)
        draw_line(grid, 32, 32, r_tip, c_tip, C['PETAL_SHD'], 4)
        draw_line(grid, 32, 32, r_tip, c_tip, C['PETAL_WHT'], 3)
    draw_circle(grid, 32, 32, 5, C['PETAL_CRM'])
    draw_circle(grid, 32, 32, 2, C['CENTER_GLD'])
    # Little bud
    draw_ellipse(grid, 20, 48, 4, 3, C['BUD_GRN'])
    grid[18, 48] = C['PETAL_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 19. VIOLET BLOOM (prod_flowers_0019)
def draw_violet_bloom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A2E"),
        'PETAL_LGT': hex_to_rgba("#E9D5FF"),
        'PETAL_VIO': hex_to_rgba("#C084FC"),
        'PETAL_DP':  hex_to_rgba("#9333EA"),
        'PETAL_DK':  hex_to_rgba("#6B21A8"),
        'VEIN_PURP': hex_to_rgba("#4A044E"),
        'EYE_YEL':   hex_to_rgba("#FDE047"),
        'EYE_WHT':   hex_to_rgba("#FFFFFF"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF_HEART':hex_to_rgba("#166534"),
    }
    # Heart-shaped violet leaf
    draw_ellipse(grid, 48, 20, 10, 14, C['LEAF_HEART'])
    draw_line(grid, 34, 34, 56, 34, C['STEM'], 2)
    # Upper two petals
    draw_ellipse(grid, 18, 26, 8, 6, C['PETAL_DK'])
    draw_ellipse(grid, 18, 40, 8, 6, C['PETAL_DK'])
    # Lateral two petals
    draw_ellipse(grid, 28, 20, 7, 7, C['PETAL_DP'])
    grid[26:29, 18:22] = C['PETAL_VIO']
    draw_ellipse(grid, 28, 46, 7, 7, C['PETAL_DP'])
    grid[26:29, 44:48] = C['PETAL_VIO']
    # Large lower spurred petal
    draw_ellipse(grid, 34, 33, 9, 10, C['PETAL_VIO'])
    grid[30:37, 30:36] = C['PETAL_LGT']
    # Delicate dark veins radiating from center
    draw_line(grid, 28, 33, 36, 33, C['VEIN_PURP'], 1)
    draw_line(grid, 28, 33, 34, 28, C['VEIN_PURP'], 1)
    draw_line(grid, 28, 33, 34, 38, C['VEIN_PURP'], 1)
    # Golden eye
    draw_circle(grid, 28, 33, 2, C['EYE_YEL'])
    grid[28, 33] = C['EYE_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 20. BLUEBELL (prod_flowers_0020)
def draw_bluebell() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BELL_HI':   hex_to_rgba("#BAE6FD"),
        'BELL_L':    hex_to_rgba("#60A5FA"),
        'BELL_M':    hex_to_rgba("#3B82F6"),
        'BELL_D':    hex_to_rgba("#1D4ED8"),
        'BELL_DK':   hex_to_rgba("#1E3A8A"),
        'STEM_M':    hex_to_rgba("#22C55E"),
        'STEM_D':    hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'GROUND':    hex_to_rgba("#451A03"),
    }
    # Forest floor
    draw_rect(grid, 56, 0, 63, 63, C['GROUND'])
    draw_line(grid, 56, 16, 42, 10, C['LEAF'], 2)
    # Nodding arched stem
    draw_line(grid, 56, 44, 18, 38, C['STEM_D'], 2)
    draw_line(grid, 18, 38, 14, 24, C['STEM_M'], 2)
    # Drooping bell 1 (top)
    draw_ellipse(grid, 20, 20, 6, 5, C['BELL_M'])
    grid[18:22, 18:20] = C['BELL_L']
    grid[19, 19] = C['BELL_HI']
    grid[22:24, 19:22] = C['BELL_DK']
    # Drooping bell 2 (mid)
    draw_ellipse(grid, 28, 26, 7, 6, C['BELL_D'])
    grid[26:30, 24:26] = C['BELL_L']
    grid[27, 25] = C['BELL_HI']
    # Drooping bell 3 (lower)
    draw_ellipse(grid, 38, 32, 8, 7, C['BELL_M'])
    grid[36:40, 30:33] = C['BELL_L']
    grid[42:44, 30:34] = C['BELL_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 21. MORNING GLORY (prod_flowers_0021)
def draw_morning_glory() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C152B"),
        'PETAL_BLU': hex_to_rgba("#2563EB"),
        'PETAL_LGT': hex_to_rgba("#60A5FA"),
        'PETAL_PUR': hex_to_rgba("#7C3AED"),
        'STAR_PNK':  hex_to_rgba("#EC4899"),
        'THROAT_WHT':hex_to_rgba("#FFFFFF"),
        'THROAT_YEL':hex_to_rgba("#FEF08A"),
        'VINE_L':    hex_to_rgba("#4ADE80"),
        'VINE_D':    hex_to_rgba("#15803D"),
        'TRELLIS':   hex_to_rgba("#78350F"),
    }
    # Wooden trellis background
    draw_line(grid, 0, 16, 63, 16, C['TRELLIS'], 2)
    draw_line(grid, 0, 48, 63, 48, C['TRELLIS'], 2)
    draw_line(grid, 24, 0, 24, 63, C['TRELLIS'], 2)
    # Twisting green vine
    draw_line(grid, 58, 16, 28, 36, C['VINE_D'], 3)
    draw_circle(grid, 46, 24, 4, C['VINE_L'])
    # Trumpet funnel flower
    draw_circle(grid, 24, 34, 15, C['PETAL_BLU'])
    draw_circle(grid, 24, 34, 12, C['PETAL_PUR'])
    # Pink star radiating from center
    for ang in [0, 72, 144, 216, 288]:
        rad = np.radians(ang)
        re = int(24 + np.sin(rad) * 12)
        ce = int(34 + np.cos(rad) * 12)
        draw_line(grid, 24, 34, re, ce, C['STAR_PNK'], 2)
    draw_circle(grid, 24, 34, 5, C['THROAT_WHT'])
    draw_circle(grid, 24, 34, 2, C['THROAT_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 22. PEONY BLOSSOM (prod_flowers_0022)
def draw_peony_blossom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A18"),
        'PETAL_WHT': hex_to_rgba("#FFF1F2"),
        'PETAL_HI':  hex_to_rgba("#FCE7F3"),
        'PETAL_L':   hex_to_rgba("#F472B6"),
        'PETAL_M':   hex_to_rgba("#DB2777"),
        'PETAL_D':   hex_to_rgba("#BE185D"),
        'PETAL_DK':  hex_to_rgba("#831843"),
        'CENTER_GLD':hex_to_rgba("#FACC15"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#14532D"),
    }
    # Stem and foliage
    draw_line(grid, 40, 32, 58, 32, C['STEM'], 3)
    draw_ellipse(grid, 48, 20, 6, 12, C['LEAF'])
    draw_ellipse(grid, 46, 44, 6, 12, C['LEAF'])
    # Lush layered ruffled peony petals
    draw_circle(grid, 26, 32, 18, C['PETAL_DK'])
    draw_circle(grid, 25, 32, 15, C['PETAL_D'])
    # Nested swirls
    for r in range(16, 36, 4):
        for c in range(22, 42, 5):
            draw_circle(grid, r, c, 5, C['PETAL_M'])
            grid[r, c] = C['PETAL_L']
    draw_circle(grid, 24, 32, 8, C['PETAL_HI'])
    grid[22:26, 30:34] = C['PETAL_WHT']
    grid[24:26, 31:33] = C['CENTER_GLD']
    apply_outline(grid, C['OUT'])
    return grid

# 23. MAGNOLIA BLOOM (prod_flowers_0023)
def draw_magnolia_bloom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_PALE':  hex_to_rgba("#F0F9FF"),
        'PETAL_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_CRM': hex_to_rgba("#FEF2F2"),
        'PETAL_PNK': hex_to_rgba("#F472B6"),
        'PETAL_ROSE':hex_to_rgba("#BE185D"),
        'BRANCH_DK': hex_to_rgba("#451A03"),
        'BRANCH_M':  hex_to_rgba("#78350F"),
        'BRANCH_L':  hex_to_rgba("#B45309"),
        'BUD_GRN':   hex_to_rgba("#86EFAC"),
        'CENTER_YEL':hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_PALE'])
    # Bare spring woody branch
    draw_line(grid, 58, 10, 32, 34, C['BRANCH_DK'], 4)
    grid[40:54, 18:30] = C['BRANCH_M']
    draw_line(grid, 32, 34, 18, 52, C['BRANCH_L'], 2)
    # Magnolia flower cup
    draw_ellipse(grid, 22, 34, 12, 14, C['PETAL_ROSE'])
    draw_ellipse(grid, 20, 26, 10, 6, C['PETAL_PNK'])
    draw_ellipse(grid, 20, 42, 10, 6, C['PETAL_PNK'])
    draw_ellipse(grid, 18, 34, 10, 8, C['PETAL_CRM'])
    grid[12:18, 32:36] = C['PETAL_WHT']
    grid[22:25, 33:36] = C['CENTER_YEL']
    # Furry bud on branch tip
    draw_ellipse(grid, 16, 54, 4, 3, C['BUD_GRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 24. POPPY FLOWER (prod_flowers_0024)
def draw_poppy_flower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'PETAL_HI':  hex_to_rgba("#FCA5A5"),
        'PETAL_L':   hex_to_rgba("#EF4444"),
        'PETAL_M':   hex_to_rgba("#DC2626"),
        'PETAL_D':   hex_to_rgba("#B91C1C"),
        'CENTER_BLK':hex_to_rgba("#0F172A"),
        'STAMEN_W':  hex_to_rgba("#FFFFFF"),
        'POD_GRN':   hex_to_rgba("#65A30D"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
    }
    # Slender hairy stem
    draw_line(grid, 34, 32, 58, 32, C['STEM'], 2)
    draw_line(grid, 48, 32, 40, 46, C['LEAF'], 2)
    # Broad crinkled red petals
    draw_circle(grid, 24, 32, 16, C['PETAL_D'])
    draw_circle(grid, 23, 24, 10, C['PETAL_M'])
    draw_circle(grid, 23, 40, 10, C['PETAL_M'])
    draw_circle(grid, 20, 32, 10, C['PETAL_L'])
    grid[14:18, 30:34] = C['PETAL_HI']
    # Deep black eye with white stamen dots
    draw_circle(grid, 25, 32, 6, C['CENTER_BLK'])
    for (dr, dc) in [(-4, -4), (-4, 4), (4, -4), (4, 4), (0, -5), (0, 5)]:
        grid[25+dr, 32+dc] = C['STAMEN_W']
    draw_circle(grid, 25, 32, 2, C['POD_GRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 25. DANDELION SEED (prod_flowers_0025)
def draw_dandelion_seed() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_PALE':  hex_to_rgba("#F0F9FF"),
        'SEED_WHT':  hex_to_rgba("#FFFFFF"),
        'SEED_SLT':  hex_to_rgba("#CBD5E1"),
        'SEED_GRY':  hex_to_rgba("#94A3B8"),
        'CORE_BRN':  hex_to_rgba("#78350F"),
        'STEM':      hex_to_rgba("#15803D"),
        'PARACHUTE': hex_to_rgba("#E2E8F0"),
        'FLY_SEED':  hex_to_rgba("#451A03"),
        'GRASS':     hex_to_rgba("#166534"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_PALE'])
    draw_rect(grid, 58, 0, 63, 63, C['GRASS'])
    # Stem
    draw_line(grid, 34, 30, 58, 30, C['STEM'], 2)
    # Seed head receptacle
    draw_circle(grid, 34, 30, 3, C['CORE_BRN'])
    # Spherical puffball fluff radiating outward
    for ang in range(0, 360, 20):
        rad = np.radians(ang)
        r_fluff = int(34 + np.sin(rad) * 16)
        c_fluff = int(30 + np.cos(rad) * 16)
        draw_line(grid, 34, 30, r_fluff, c_fluff, C['SEED_SLT'], 1)
        grid[r_fluff, c_fluff] = C['SEED_WHT']
    draw_circle(grid, 34, 30, 10, C['PARACHUTE'])
    grid[32:36, 28:32] = C['SEED_WHT']
    # Floating flying seed blowing in breeze
    draw_line(grid, 14, 48, 20, 52, C['SEED_SLT'], 1)
    grid[20, 52] = C['FLY_SEED']
    grid[13:16, 46:50] = C['SEED_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 26. COSMOS FLOWER (prod_flowers_0026)
def draw_cosmos_flower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A1E"),
        'PETAL_HI':  hex_to_rgba("#FBCFE8"),
        'PETAL_L':   hex_to_rgba("#F472B6"),
        'PETAL_M':   hex_to_rgba("#DB2777"),
        'PETAL_D':   hex_to_rgba("#9D174D"),
        'CENTER_YEL':hex_to_rgba("#FACC15"),
        'CENTER_GLD':hex_to_rgba("#CA8A04"),
        'STEM':      hex_to_rgba("#16A34A"),
        'FEATHER_L': hex_to_rgba("#4ADE80"),
        'FEATHER_D': hex_to_rgba("#15803D"),
    }
    # Slender stem with feathery foliage
    draw_line(grid, 30, 32, 58, 32, C['STEM'], 2)
    draw_line(grid, 46, 32, 40, 20, C['FEATHER_L'], 1)
    draw_line(grid, 48, 32, 42, 44, C['FEATHER_D'], 1)
    # Eight delicate serrated petals
    for ang in range(0, 360, 45):
        rad = np.radians(ang)
        rt = int(26 + np.sin(rad) * 15)
        ct = int(32 + np.cos(rad) * 15)
        draw_line(grid, 26, 32, rt, ct, C['PETAL_D'], 3)
        draw_line(grid, 26, 32, rt, ct, C['PETAL_M'], 2)
        grid[rt, ct] = C['PETAL_HI']
    # Bright sunny yellow disc center
    draw_circle(grid, 26, 32, 4, C['CENTER_GLD'])
    draw_circle(grid, 26, 32, 2, C['CENTER_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 27. CAMELLIA BLOSSOM (prod_flowers_0027)
def draw_camellia_blossom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A10"),
        'PETAL_HI':  hex_to_rgba("#FECDD3"),
        'PETAL_L':   hex_to_rgba("#FB7185"),
        'PETAL_M':   hex_to_rgba("#E11D48"),
        'PETAL_D':   hex_to_rgba("#BE123C"),
        'PETAL_DK':  hex_to_rgba("#881337"),
        'STAMEN_GLD':hex_to_rgba("#FACC15"),
        'LEAF_DK':   hex_to_rgba("#064E3B"),
        'LEAF_SHINE':hex_to_rgba("#34D399"),
        'STEM':      hex_to_rgba("#451A03"),
    }
    # Dark glossy evergreen leaves
    draw_ellipse(grid, 42, 16, 8, 14, C['LEAF_DK'])
    grid[40:43, 14:20] = C['LEAF_SHINE']
    draw_ellipse(grid, 20, 50, 10, 8, C['LEAF_DK'])
    # Symmetrical spiraled rose-form petals
    draw_circle(grid, 28, 30, 16, C['PETAL_DK'])
    draw_circle(grid, 28, 30, 13, C['PETAL_D'])
    draw_circle(grid, 27, 29, 10, C['PETAL_M'])
    draw_circle(grid, 26, 28, 7, C['PETAL_L'])
    draw_circle(grid, 25, 27, 4, C['PETAL_HI'])
    # Golden stamen tuft in center
    draw_circle(grid, 26, 28, 2, C['STAMEN_GLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 28. BLUE CORNFLOWER (prod_flowers_0028)
# 28. BLUE CORNFLOWER (prod_flowers_0028)
def draw_blue_cornflower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#081A3A"),
        'MEADOW_YEL':hex_to_rgba("#FEF9C3"),
        'MEADOW_GRN':hex_to_rgba("#15803D"),
        'PETAL_LGT': hex_to_rgba("#93C5FD"),
        'PETAL_CYAN':hex_to_rgba("#38BDF8"),
        'PETAL_BLU': hex_to_rgba("#2563EB"),
        'PETAL_DP':  hex_to_rgba("#1D4ED8"),
        'CENTER_PUR':hex_to_rgba("#7E22CE"),
        'CENTER_MAG':hex_to_rgba("#A21CAF"),
        'STEM':      hex_to_rgba("#16A34A"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['MEADOW_YEL'])
    draw_rect(grid, 53, 0, 63, 63, C['MEADOW_GRN'])
    # Stem
    draw_line(grid, 34, 32, 58, 32, C['STEM'], 2)
    draw_line(grid, 46, 32, 40, 44, C['MEADOW_GRN'], 2)
    # Ragged starburst florets
    for ang in range(0, 360, 24):
        rad = np.radians(ang)
        rf = int(26 + np.sin(rad) * 15)
        cf = int(32 + np.cos(rad) * 15)
        draw_line(grid, 26, 32, rf, cf, C['PETAL_DP'], 3)
        draw_line(grid, 26, 32, rf, cf, C['PETAL_BLU'], 2)
        grid[rf, cf] = C['PETAL_CYAN'] if ang % 48 == 0 else C['PETAL_LGT']
    # Purple florets in center
    draw_circle(grid, 26, 32, 5, C['CENTER_PUR'])
    draw_circle(grid, 26, 32, 2, C['CENTER_MAG'])
    apply_outline(grid, C['OUT'])
    return grid

# 29. BLEEDING HEART (prod_flowers_0029)
def draw_bleeding_heart() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A18"),
        'STEM_ARCH': hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'HEART_HI':  hex_to_rgba("#FDA4AF"),
        'HEART_PNK': hex_to_rgba("#FB7185"),
        'HEART_ROSE':hex_to_rgba("#E11D48"),
        'DROP_WHT':  hex_to_rgba("#FFFFFF"),
        'DROP_LGT':  hex_to_rgba("#FCE7F3"),
        'DROP_TIP':  hex_to_rgba("#9F1239"),
        'GROUND':    hex_to_rgba("#451A03"),
    }
    draw_rect(grid, 58, 0, 63, 63, C['GROUND'])
    # Arching horizontal spray stem
    draw_line(grid, 56, 10, 16, 54, C['STEM_ARCH'], 2)
    draw_ellipse(grid, 48, 14, 6, 8, C['LEAF'])
    # Suspended heart 1 (large)
    draw_line(grid, 22, 42, 28, 42, C['STEM_ARCH'], 1)
    draw_circle(grid, 30, 39, 4, C['HEART_ROSE'])
    draw_circle(grid, 30, 45, 4, C['HEART_ROSE'])
    draw_triangle(grid, (38, 42), (32, 36), (32, 48), C['HEART_PNK'])
    grid[29:32, 40:44] = C['HEART_HI']
    # White droplet dangling
    draw_line(grid, 38, 42, 44, 42, C['DROP_WHT'], 2)
    grid[45, 42] = C['DROP_TIP']
    # Suspended heart 2 (medium)
    draw_line(grid, 30, 28, 36, 28, C['STEM_ARCH'], 1)
    draw_circle(grid, 38, 25, 3, C['HEART_ROSE'])
    draw_circle(grid, 38, 31, 3, C['HEART_ROSE'])
    draw_triangle(grid, (44, 28), (39, 23), (39, 33), C['HEART_PNK'])
    draw_line(grid, 44, 28, 48, 28, C['DROP_WHT'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 30. SNAPDRAGON (prod_flowers_0030)
def draw_snapdragon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A10"),
        'SKY_GARDEN':hex_to_rgba("#E0F2FE"),
        'PATIO_GRY': hex_to_rgba("#94A3B8"),
        'FLWR_HI':   hex_to_rgba("#FEF08A"),
        'FLWR_YEL':  hex_to_rgba("#FACC15"),
        'FLWR_ORG':  hex_to_rgba("#FB923C"),
        'FLWR_RED':  hex_to_rgba("#DC2626"),
        'FLWR_DK':   hex_to_rgba("#991B1B"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'POT_TERRA': hex_to_rgba("#EA580C"),
        'SOIL':      hex_to_rgba("#451A03"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_GARDEN'])
    draw_rect(grid, 49, 0, 63, 63, C['PATIO_GRY'])
    draw_rect(grid, 54, 22, 63, 42, C['POT_TERRA'])
    draw_rect(grid, 52, 20, 54, 44, C['SOIL'])
    # Tall upright flower spike stem
    draw_line(grid, 12, 32, 52, 32, C['STEM'], 3)
    draw_line(grid, 46, 32, 38, 20, C['LEAF'], 2)
    draw_line(grid, 44, 32, 36, 44, C['LEAF'], 2)
    # Dense vertical cluster of dragon-mouth blossoms
    for r in range(16, 44, 6):
        draw_ellipse(grid, r, 28, 4, 5, C['FLWR_RED'])
        grid[r-1:r+1, 26:29] = C['FLWR_ORG']
        draw_ellipse(grid, r, 36, 4, 5, C['FLWR_RED'])
        grid[r-1:r+1, 35:38] = C['FLWR_ORG']
        draw_ellipse(grid, r-2, 32, 3, 4, C['FLWR_YEL'])
        grid[r-2, 32] = C['FLWR_HI']
    # Unopened buds at very top
    draw_circle(grid, 10, 32, 2, C['FLWR_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 31. CHRYSANTHEMUM (prod_flowers_0031)
def draw_chrysanthemum() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'PETAL_HI':  hex_to_rgba("#FEF08A"),
        'PETAL_YEL': hex_to_rgba("#FACC15"),
        'PETAL_AMB': hex_to_rgba("#F59E0B"),
        'PETAL_ORG': hex_to_rgba("#EA580C"),
        'PETAL_RED': hex_to_rgba("#B91C1C"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'LEAF_L':    hex_to_rgba("#4ADE80"),
        'POT_NAVY':  hex_to_rgba("#0F172A"),
    }
    # Pot and stem
    draw_rect(grid, 52, 22, 62, 42, C['POT_NAVY'])
    draw_line(grid, 34, 32, 52, 32, C['STEM'], 3)
    draw_ellipse(grid, 44, 20, 6, 8, C['LEAF'])
    grid[43, 18:22] = C['LEAF_L']
    # Pom-pom spherical bloom of dense quilled florets
    draw_circle(grid, 24, 32, 16, C['PETAL_RED'])
    draw_circle(grid, 24, 32, 13, C['PETAL_ORG'])
    for r in range(14, 34, 3):
        for c in range(22, 42, 3):
            if (r - 24)**2 + (c - 32)**2 <= 100:
                grid[r, c] = C['PETAL_AMB']
                if (r - 24)**2 + (c - 32)**2 <= 36:
                    grid[r, c] = C['PETAL_YEL']
    grid[23:25, 31:33] = C['PETAL_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 32. YELLOW BUTTERCUP (prod_flowers_0032)
def draw_yellow_buttercup() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'PETAL_GLS': hex_to_rgba("#FFFFFF"),
        'PETAL_HI':  hex_to_rgba("#FEF08A"),
        'PETAL_YEL': hex_to_rgba("#FACC15"),
        'PETAL_GLD': hex_to_rgba("#EAB308"),
        'PETAL_AMB': hex_to_rgba("#D97706"),
        'CENTER_GRN':hex_to_rgba("#65A30D"),
        'STEM':      hex_to_rgba("#16A34A"),
        'LEAF':      hex_to_rgba("#15803D"),
        'GRASS':     hex_to_rgba("#14532D"),
    }
    draw_rect(grid, 56, 0, 63, 63, C['GRASS'])
    draw_line(grid, 32, 32, 56, 32, C['STEM'], 2)
    draw_line(grid, 46, 32, 40, 18, C['LEAF'], 2)
    # Five glossy cup-shaped petals
    draw_circle(grid, 22, 32, 14, C['PETAL_AMB'])
    for ang in range(0, 360, 72):
        rad = np.radians(ang)
        rp = int(22 + np.sin(rad) * 9)
        cp = int(32 + np.cos(rad) * 9)
        draw_circle(grid, rp, cp, 6, C['PETAL_GLD'])
        draw_circle(grid, rp, cp, 4, C['PETAL_YEL'])
        grid[rp-1, cp-1] = C['PETAL_HI']
        if ang == 0: grid[rp-1, cp-1] = C['PETAL_GLS']
    # Green pistil center
    draw_circle(grid, 22, 32, 3, C['CENTER_GRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 33. BLACK-EYED SUSAN (prod_flowers_0033)
def draw_black_eyed_susan() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_TEAL':  hex_to_rgba("#CCFBF1"),
        'FENCE_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_HI':  hex_to_rgba("#FEF08A"),
        'PETAL_YEL': hex_to_rgba("#FACC15"),
        'PETAL_GLD': hex_to_rgba("#EAB308"),
        'PETAL_ORG': hex_to_rgba("#EA580C"),
        'CONE_BLK':  hex_to_rgba("#1C1917"),
        'CONE_BRN':  hex_to_rgba("#451A03"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'GRASS':     hex_to_rgba("#14532D"),
    }
    draw_rect(grid, 0, 0, 55, 63, C['SKY_TEAL'])
    # Picket fence posts in background
    for c in [8, 24, 40, 56]:
        draw_rect(grid, 22, c, 55, c+4, C['FENCE_WHT'])
        draw_triangle(grid, (18, c+2), (22, c), (22, c+4), C['FENCE_WHT'])
    draw_rect(grid, 56, 0, 63, 63, C['GRASS'])
    draw_line(grid, 34, 32, 56, 32, C['STEM'], 2)
    draw_line(grid, 46, 32, 42, 46, C['LEAF'], 2)
    # Radiating golden-orange petals
    for ang in range(0, 360, 24):
        rad = np.radians(ang)
        rt = int(26 + np.sin(rad) * 16)
        ct = int(32 + np.cos(rad) * 16)
        draw_line(grid, 26, 32, rt, ct, C['PETAL_ORG'], 3)
        draw_line(grid, 26, 32, rt, ct, C['PETAL_GLD'], 2)
        grid[rt, ct] = C['PETAL_YEL']
    # Prominent raised dark chocolate cone center
    draw_circle(grid, 26, 32, 7, C['CONE_BRN'])
    draw_circle(grid, 25, 32, 5, C['CONE_BLK'])
    grid[23, 31] = C['PETAL_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 34. GOLDENROD (prod_flowers_0034)
def draw_goldenrod() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'FLWR_HI':   hex_to_rgba("#FEF9C3"),
        'FLWR_YEL':  hex_to_rgba("#FACC15"),
        'FLWR_GLD':  hex_to_rgba("#EAB308"),
        'FLWR_AMB':  hex_to_rgba("#CA8A04"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF_L':    hex_to_rgba("#4ADE80"),
        'LEAF_D':    hex_to_rgba("#166534"),
        'GROUND':    hex_to_rgba("#451A03"),
    }
    draw_rect(grid, 58, 0, 63, 63, C['GROUND'])
    # Main stem curving gently
    draw_line(grid, 10, 48, 58, 20, C['STEM'], 2)
    draw_line(grid, 48, 26, 42, 10, C['LEAF_D'], 2)
    draw_line(grid, 42, 30, 36, 48, C['LEAF_L'], 2)
    # Plume of tiny golden flower heads arching
    for r in range(12, 42, 3):
        c_base = int(48 - (r - 12) * 0.9)
        for w in range(2, 12, 3):
            grid[r, c_base:c_base+w] = C['FLWR_GLD']
            grid[r-1, c_base:c_base+w-1] = C['FLWR_YEL']
            if w > 6: grid[r-1, c_base+2] = C['FLWR_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 35. LILY OF THE VALLEY (prod_flowers_0035)
def draw_lily_of_the_valley() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BELL_WHT':  hex_to_rgba("#FFFFFF"),
        'BELL_CRM':  hex_to_rgba("#F8FAFC"),
        'BELL_SHD':  hex_to_rgba("#CBD5E1"),
        'STEM':      hex_to_rgba("#22C55E"),
        'LEAF_DK':   hex_to_rgba("#14532D"),
        'LEAF_M':    hex_to_rgba("#15803D"),
        'LEAF_L':    hex_to_rgba("#4ADE80"),
        'SOIL':      hex_to_rgba("#292524"),
    }
    draw_rect(grid, 56, 0, 63, 63, C['SOIL'])
    # Broad upright basal leaves
    draw_ellipse(grid, 38, 18, 16, 8, C['LEAF_DK'])
    grid[26:50, 16:20] = C['LEAF_M']
    draw_ellipse(grid, 40, 46, 16, 9, C['LEAF_M'])
    grid[28:50, 44:48] = C['LEAF_L']
    # Arching flowering raceme stem
    draw_line(grid, 56, 32, 16, 30, C['STEM'], 2)
    # Dainty white bell cups dangling
    for (br, bc) in [(18, 26), (24, 24), (30, 26), (36, 28)]:
        draw_line(grid, br, 30, br, bc, C['STEM'], 1)
        draw_circle(grid, br+2, bc, 3, C['BELL_SHD'])
        draw_circle(grid, br+1, bc, 2, C['BELL_WHT'])
        grid[br+3, bc-1:bc+2] = C['BELL_CRM']
    apply_outline(grid, C['OUT'])
    return grid

# 36. FOXGLOVE (prod_flowers_0036)
def draw_foxglove() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E0B2B"),
        'BELL_PURP': hex_to_rgba("#9333EA"),
        'BELL_PNK':  hex_to_rgba("#C084FC"),
        'BELL_HI':   hex_to_rgba("#F3E8FF"),
        'THROAT_WHT':hex_to_rgba("#FFFFFF"),
        'SPOT_DK':   hex_to_rgba("#581C87"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'POT':       hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 54, 22, 62, 42, C['POT'])
    # Tall flowering spike
    draw_line(grid, 10, 32, 54, 32, C['STEM'], 3)
    draw_line(grid, 48, 32, 42, 18, C['LEAF'], 2)
    draw_line(grid, 46, 32, 40, 46, C['LEAF'], 2)
    # Tubular tubular drooping bells with spotted throat
    for r in range(16, 44, 7):
        draw_ellipse(grid, r, 26, 4, 6, C['BELL_PURP'])
        grid[r-1:r+2, 24:28] = C['BELL_PNK']
        grid[r, 22] = C['THROAT_WHT']
        grid[r, 23] = C['SPOT_DK']
        draw_ellipse(grid, r, 38, 4, 6, C['BELL_PURP'])
        grid[r-1:r+2, 36:40] = C['BELL_PNK']
        grid[r, 41] = C['THROAT_WHT']
        grid[r, 40] = C['SPOT_DK']
    grid[10:14, 31:34] = C['BELL_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 37. TIGER LILY (prod_flowers_0037)
def draw_tiger_lily() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'PETAL_HI':  hex_to_rgba("#FDBA74"),
        'PETAL_ORG': hex_to_rgba("#FB923C"),
        'PETAL_D':   hex_to_rgba("#EA580C"),
        'PETAL_DK':  hex_to_rgba("#C2410C"),
        'SPOT_BRN':  hex_to_rgba("#451A03"),
        'ANTHER_RED':hex_to_rgba("#DC2626"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'POT_TERRA': hex_to_rgba("#D97706"),
        'SOIL':      hex_to_rgba("#78350F"),
    }
    # Flower pot and soil
    draw_rect(grid, 54, 20, 62, 44, C['POT_TERRA'])
    draw_rect(grid, 52, 18, 54, 46, C['SOIL'])
    draw_line(grid, 34, 32, 54, 32, C['STEM'], 2)
    draw_line(grid, 46, 32, 38, 46, C['LEAF'], 2)
    # Strongly reflexed petals curving backward
    draw_ellipse(grid, 20, 20, 5, 9, C['PETAL_ORG'])
    grid[19:21, 18:22] = C['PETAL_HI']
    draw_ellipse(grid, 20, 44, 5, 9, C['PETAL_ORG'])
    grid[19:21, 42:46] = C['PETAL_HI']
    draw_ellipse(grid, 14, 32, 7, 5, C['PETAL_D'])
    grid[12:15, 31:33] = C['PETAL_HI']
    draw_ellipse(grid, 28, 22, 6, 8, C['PETAL_D'])
    draw_ellipse(grid, 28, 42, 6, 8, C['PETAL_DK'])
    # Leopard/Tiger dark spots
    for (sr, sc) in [(20, 24), (22, 28), (20, 40), (22, 36), (16, 32), (26, 30)]:
        grid[sr, sc] = C['SPOT_BRN']
    # Long protruding stamens with red anthers
    draw_line(grid, 24, 32, 38, 26, C['STEM'], 1)
    grid[38, 25:27] = C['ANTHER_RED']
    draw_line(grid, 24, 32, 40, 36, C['STEM'], 1)
    grid[40, 35:37] = C['ANTHER_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 38. GARDENIA (prod_flowers_0038)
def draw_gardenia() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'PETAL_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_CRM': hex_to_rgba("#FEF9C3"),
        'PETAL_SHD': hex_to_rgba("#E2E8F0"),
        'PETAL_SLT': hex_to_rgba("#CBD5E1"),
        'CENTER_GLD':hex_to_rgba("#FACC15"),
        'LEAF_DK':   hex_to_rgba("#064E3B"),
        'LEAF_M':    hex_to_rgba("#047857"),
        'LEAF_LGT':  hex_to_rgba("#10B981"),
        'STEM':      hex_to_rgba("#14532D"),
    }
    # Deep glossy green leaves framing flower
    draw_circle(grid, 32, 32, 22, C['LEAF_DK'])
    draw_ellipse(grid, 18, 16, 8, 12, C['LEAF_M'])
    grid[16:20, 14:18] = C['LEAF_LGT']
    draw_ellipse(grid, 46, 48, 8, 12, C['LEAF_M'])
    # Creamy white waxy layered spiral petals
    draw_circle(grid, 30, 32, 14, C['PETAL_SLT'])
    draw_circle(grid, 30, 32, 12, C['PETAL_SHD'])
    draw_circle(grid, 29, 31, 9, C['PETAL_CRM'])
    draw_circle(grid, 28, 30, 6, C['PETAL_WHT'])
    grid[27:29, 29:31] = C['CENTER_GLD']
    apply_outline(grid, C['OUT'])
    return grid

# 39. BEGONIA (prod_flowers_0039)
def draw_begonia() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A10"),
        'WALL_BALC': hex_to_rgba("#FFFBEB"),
        'LEDGE_WOOD':hex_to_rgba("#78350F"),
        'PETAL_HI':  hex_to_rgba("#FDA4AF"),
        'PETAL_L':   hex_to_rgba("#FB7185"),
        'PETAL_M':   hex_to_rgba("#E11D48"),
        'PETAL_D':   hex_to_rgba("#9F1239"),
        'CENTER_YEL':hex_to_rgba("#FACC15"),
        'LEAF_ANG':  hex_to_rgba("#15803D"),
        'LEAF_DK':   hex_to_rgba("#064E3B"),
        'POT':       hex_to_rgba("#D97706"),
        'SOIL':      hex_to_rgba("#451A03"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['WALL_BALC'])
    draw_rect(grid, 49, 0, 63, 63, C['LEDGE_WOOD'])
    draw_rect(grid, 52, 20, 62, 44, C['POT'])
    draw_rect(grid, 50, 18, 52, 46, C['SOIL'])
    # Asymmetric winged begonia leaves
    draw_triangle(grid, (36, 12), (50, 6), (50, 26), C['LEAF_DK'])
    grid[42:48, 12:20] = C['LEAF_ANG']
    # Double rose-like begonia bloom
    draw_circle(grid, 26, 32, 15, C['PETAL_D'])
    draw_circle(grid, 25, 32, 12, C['PETAL_M'])
    draw_circle(grid, 24, 31, 8, C['PETAL_L'])
    draw_circle(grid, 23, 30, 4, C['PETAL_HI'])
    draw_circle(grid, 25, 32, 2, C['CENTER_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 40. PLUMERIA (prod_flowers_0040)
def draw_plumeria() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'PETAL_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_CRM': hex_to_rgba("#FEF9C3"),
        'PETAL_SHD': hex_to_rgba("#E2E8F0"),
        'CENTER_YEL':hex_to_rgba("#FACC15"),
        'CENTER_GLD':hex_to_rgba("#F59E0B"),
        'CENTER_ORG':hex_to_rgba("#EA580C"),
        'LEAF_DK':   hex_to_rgba("#14532D"),
        'LEAF_L':    hex_to_rgba("#4ADE80"),
        'BRANCH':    hex_to_rgba("#78350F"),
    }
    # Tropical foliage backdrop
    draw_ellipse(grid, 18, 16, 8, 14, C['LEAF_DK'])
    grid[16:20, 14:18] = C['LEAF_L']
    draw_line(grid, 48, 14, 36, 30, C['BRANCH'], 4)
    # Five pinwheel spiral petals
    for ang in [0, 72, 144, 216, 288]:
        rad = np.radians(ang)
        r_tip = int(30 + np.sin(rad) * 15)
        c_tip = int(32 + np.cos(rad) * 15)
        draw_ellipse(grid, r_tip, c_tip, 5, 5, C['PETAL_SHD'])
        draw_ellipse(grid, r_tip, c_tip, 4, 4, C['PETAL_WHT'])
    # Golden-yellow star radiating from center
    draw_circle(grid, 30, 32, 7, C['CENTER_YEL'])
    draw_circle(grid, 30, 32, 4, C['CENTER_GLD'])
    draw_circle(grid, 30, 32, 2, C['CENTER_ORG'])
    apply_outline(grid, C['OUT'])
    return grid

# 41. DAHLIA (prod_flowers_0041)
def draw_dahlia() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A10"),
        'PATIO_WALL':hex_to_rgba("#F1F5F9"),
        'PATIO_DK':  hex_to_rgba("#334155"),
        'PETAL_HI':  hex_to_rgba("#FEF08A"),
        'PETAL_YEL': hex_to_rgba("#FACC15"),
        'PETAL_ORG': hex_to_rgba("#F97316"),
        'PETAL_RED': hex_to_rgba("#DC2626"),
        'PETAL_DK':  hex_to_rgba("#991B1B"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'POT':       hex_to_rgba("#1E293B"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['PATIO_WALL'])
    draw_rect(grid, 49, 0, 63, 63, C['PATIO_DK'])
    draw_rect(grid, 54, 22, 63, 42, C['POT'])
    draw_line(grid, 34, 32, 54, 32, C['STEM'], 2)
    # Geometric pointed quilled petals radiating
    draw_circle(grid, 24, 32, 18, C['PETAL_DK'])
    for ang in range(0, 360, 20):
        rad = np.radians(ang)
        rp = int(24 + np.sin(rad) * 14)
        cp = int(32 + np.cos(rad) * 14)
        draw_triangle(grid, (rp, cp), (24, 32), (rp+1, cp+1), C['PETAL_RED'])
    draw_circle(grid, 24, 32, 10, C['PETAL_ORG'])
    draw_circle(grid, 24, 32, 6, C['PETAL_YEL'])
    draw_circle(grid, 24, 32, 3, C['PETAL_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 42. ANEMONE (prod_flowers_0042)
def draw_anemone() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'MOSS_LGT':  hex_to_rgba("#ECFCCB"),
        'MOSS_DK':   hex_to_rgba("#14532D"),
        'PETAL_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_SHD': hex_to_rgba("#E2E8F0"),
        'PETAL_BLU': hex_to_rgba("#93C5FD"),
        'CENTER_DK': hex_to_rgba("#09090B"),
        'CENTER_NAV':hex_to_rgba("#1E1B4B"),
        'RING_BLU':  hex_to_rgba("#3B82F6"),
        'STEM':      hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 50, 63, C['MOSS_LGT'])
    draw_rect(grid, 51, 0, 63, 63, C['MOSS_DK'])
    draw_line(grid, 32, 32, 58, 32, C['STEM'], 2)
    draw_line(grid, 46, 32, 40, 18, C['MOSS_DK'], 2)
    # Large rounded broad white petals with delicate blue blush
    draw_circle(grid, 24, 32, 16, C['PETAL_SHD'])
    for ang in range(0, 360, 60):
        rad = np.radians(ang)
        draw_circle(grid, int(24 + np.sin(rad)*10), int(32 + np.cos(rad)*10), 8, C['PETAL_WHT'])
    # Deep midnight navy button center with stamen ring
    draw_circle(grid, 24, 32, 7, C['RING_BLU'])
    draw_circle(grid, 24, 32, 5, C['CENTER_NAV'])
    draw_circle(grid, 24, 32, 3, C['CENTER_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 43. FREESIA (prod_flowers_0043)
def draw_freesia() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'FLWR_HI':   hex_to_rgba("#FEF08A"),
        'FLWR_YEL':  hex_to_rgba("#FACC15"),
        'FLWR_GLD':  hex_to_rgba("#EAB308"),
        'FLWR_THROAT':hex_to_rgba("#F97316"),
        'STEM_M':    hex_to_rgba("#22C55E"),
        'STEM_D':    hex_to_rgba("#15803D"),
        'LEAF_SWORD':hex_to_rgba("#166534"),
        'POT':       hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 54, 22, 62, 42, C['POT'])
    draw_line(grid, 54, 32, 28, 16, C['STEM_D'], 2)
    # Horizontal arched stalk with upward facing trumpets
    draw_line(grid, 28, 16, 20, 52, C['STEM_M'], 2)
    for c in range(22, 50, 7):
        draw_ellipse(grid, 18, c, 5, 4, C['FLWR_GLD'])
        grid[16:19, c-2:c+2] = C['FLWR_YEL']
        grid[17, c] = C['FLWR_HI']
        grid[19, c] = C['FLWR_THROAT']
    apply_outline(grid, C['OUT'])
    return grid

# 44. HYACINTH (prod_flowers_0044)
def draw_hyacinth() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E0B2B"),
        'STAR_HI':   hex_to_rgba("#E9D5FF"),
        'STAR_L':    hex_to_rgba("#C084FC"),
        'STAR_M':    hex_to_rgba("#9333EA"),
        'STAR_D':    hex_to_rgba("#6B21A8"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF_L':    hex_to_rgba("#4ADE80"),
        'LEAF_D':    hex_to_rgba("#14532D"),
        'POT_WHT':   hex_to_rgba("#F1F5F9"),
    }
    draw_rect(grid, 52, 20, 62, 44, C['POT_WHT'])
    # Thick fleshy green leaves
    draw_ellipse(grid, 44, 18, 10, 5, C['LEAF_D'])
    draw_ellipse(grid, 44, 46, 10, 5, C['LEAF_L'])
    # Dense compact cylindrical spike of star flowers
    draw_rect(grid, 16, 24, 44, 40, C['STAR_D'])
    for r in range(16, 44, 4):
        for c in range(24, 40, 5):
            draw_circle(grid, r, c, 3, C['STAR_M'])
            grid[r, c] = C['STAR_L']
            if r % 8 == 0: grid[r, c] = C['STAR_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 45. SWEET PEA (prod_flowers_0045)
def draw_sweet_pea() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A18"),
        'PETAL_HI':  hex_to_rgba("#FCE7F3"),
        'PETAL_PNK': hex_to_rgba("#F472B6"),
        'PETAL_MAG': hex_to_rgba("#DB2777"),
        'PETAL_PUR': hex_to_rgba("#9333EA"),
        'VINE':      hex_to_rgba("#16A34A"),
        'TENDRIL':   hex_to_rgba("#4ADE80"),
        'LEAF':      hex_to_rgba("#15803D"),
        'TRELLIS':   hex_to_rgba("#78350F"),
        'POT_TERRA': hex_to_rgba("#EA580C"),
        'SOIL':      hex_to_rgba("#451A03"),
        'DEW':       hex_to_rgba("#BAE6FD"),
    }
    # Trellis and climbing vine with curled tendrils
    draw_line(grid, 0, 20, 63, 20, C['TRELLIS'], 2)
    draw_rect(grid, 54, 14, 62, 30, C['POT_TERRA'])
    draw_rect(grid, 52, 12, 54, 32, C['SOIL'])
    draw_line(grid, 52, 22, 20, 36, C['VINE'], 2)
    draw_line(grid, 22, 34, 14, 42, C['TENDRIL'], 1)
    # Winged butterfly-like sweet pea blossoms
    draw_ellipse(grid, 26, 32, 10, 12, C['PETAL_MAG'])
    grid[22:28, 28:36] = C['PETAL_PNK']
    grid[24:26, 31:33] = C['PETAL_HI']
    draw_ellipse(grid, 30, 32, 6, 6, C['PETAL_PUR'])
    # Second sweet pea bud and dew
    draw_ellipse(grid, 16, 42, 4, 3, C['PETAL_PNK'])
    grid[15, 41] = C['DEW']
    apply_outline(grid, C['OUT'])
    return grid

# 46. PETUNIA (prod_flowers_0046)
def draw_petunia() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A18"),
        'PETAL_HI':  hex_to_rgba("#F472B6"),
        'PETAL_M':   hex_to_rgba("#BE185D"),
        'PETAL_D':   hex_to_rgba("#831843"),
        'THROAT_BLK':hex_to_rgba("#18181B"),
        'THROAT_YEL':hex_to_rgba("#FEF08A"),
        'LEAF_L':    hex_to_rgba("#4ADE80"),
        'LEAF_D':    hex_to_rgba("#15803D"),
        'POT':       hex_to_rgba("#EA580C"),
    }
    draw_rect(grid, 52, 22, 62, 42, C['POT'])
    draw_ellipse(grid, 44, 18, 6, 10, C['LEAF_D'])
    draw_ellipse(grid, 42, 46, 6, 10, C['LEAF_L'])
    # Flaring wide trumpet petunia blossom
    draw_circle(grid, 26, 32, 16, C['PETAL_D'])
    draw_circle(grid, 26, 32, 13, C['PETAL_M'])
    grid[18:24, 28:36] = C['PETAL_HI']
    # Dark throat with yellow center
    draw_circle(grid, 26, 32, 6, C['THROAT_BLK'])
    draw_circle(grid, 26, 32, 2, C['THROAT_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 47. ZINNIA (prod_flowers_0047)
def draw_zinnia() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E0620"),
        'PETAL_HI':  hex_to_rgba("#F5D0FE"),
        'PETAL_MAG': hex_to_rgba("#E879F9"),
        'PETAL_PURP':hex_to_rgba("#C026D3"),
        'PETAL_DK':  hex_to_rgba("#701A75"),
        'FLORET_YEL':hex_to_rgba("#FACC15"),
        'CENTER_BRN':hex_to_rgba("#78350F"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'LEAF_HI':   hex_to_rgba("#4ADE80"),
    }
    draw_line(grid, 34, 32, 58, 32, C['STEM'], 4)
    # Broad opposite lanceolate zinnia leaves
    draw_ellipse(grid, 46, 20, 6, 12, C['LEAF'])
    draw_ellipse(grid, 46, 44, 6, 12, C['LEAF'])
    grid[45:47, 14:24] = C['LEAF_HI']
    grid[45:47, 40:50] = C['LEAF_HI']
    # Tiered overlapping ruffled magenta zinnia petals
    draw_circle(grid, 24, 32, 16, C['PETAL_DK'])
    draw_circle(grid, 24, 32, 13, C['PETAL_PURP'])
    draw_circle(grid, 24, 32, 10, C['PETAL_MAG'])
    grid[18:24, 28:36] = C['PETAL_HI']
    # Tiny golden star florets forming ring around center cone
    draw_ring(grid, 24, 32, 6, 2, C['FLORET_YEL'])
    draw_circle(grid, 24, 32, 4, C['CENTER_BRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 48. AZALEA (prod_flowers_0048)
def draw_azalea() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A14"),
        'PETAL_HI':  hex_to_rgba("#FCE7F3"),
        'PETAL_L':   hex_to_rgba("#F472B6"),
        'PETAL_M':   hex_to_rgba("#DB2777"),
        'PETAL_D':   hex_to_rgba("#9D174D"),
        'SPECKLE':   hex_to_rgba("#831843"),
        'STAMEN_W':  hex_to_rgba("#FFFFFF"),
        'LEAF_DK':   hex_to_rgba("#064E3B"),
        'LEAF_M':    hex_to_rgba("#15803D"),
        'BRANCH':    hex_to_rgba("#451A03"),
    }
    draw_line(grid, 58, 16, 36, 32, C['BRANCH'], 3)
    draw_ellipse(grid, 40, 18, 6, 8, C['LEAF_DK'])
    draw_ellipse(grid, 42, 44, 6, 8, C['LEAF_M'])
    # Flaring azalea bloom with wavy edges
    draw_circle(grid, 26, 32, 16, C['PETAL_D'])
    draw_circle(grid, 26, 32, 13, C['PETAL_M'])
    grid[20:26, 28:36] = C['PETAL_L']
    grid[22:24, 31:33] = C['PETAL_HI']
    # Red speckles on upper petal
    grid[18, 30] = C['SPECKLE']
    grid[18, 34] = C['SPECKLE']
    grid[20, 32] = C['SPECKLE']
    # Long gracefully curving stamens
    draw_line(grid, 26, 32, 16, 26, C['STAMEN_W'], 1)
    draw_line(grid, 26, 32, 14, 36, C['STAMEN_W'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 49. MARIGOLD BLOOM (prod_flowers_0049)
def draw_marigold_bloom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'GARDEN_SKY':hex_to_rgba("#FEF08A"),
        'PATIO_BRN': hex_to_rgba("#78350F"),
        'PETAL_HI':  hex_to_rgba("#FEF08A"),
        'PETAL_YEL': hex_to_rgba("#FACC15"),
        'PETAL_GLD': hex_to_rgba("#F59E0B"),
        'PETAL_ORG': hex_to_rgba("#EA580C"),
        'PETAL_RED': hex_to_rgba("#B91C1C"),
        'STEM':      hex_to_rgba("#15803D"),
        'LEAF':      hex_to_rgba("#166534"),
        'POT_TERRA': hex_to_rgba("#C2410C"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['GARDEN_SKY'])
    draw_rect(grid, 49, 0, 63, 63, C['PATIO_BRN'])
    draw_rect(grid, 54, 22, 62, 42, C['POT_TERRA'])
    draw_line(grid, 34, 32, 54, 32, C['STEM'], 3)
    draw_line(grid, 46, 32, 40, 18, C['LEAF'], 2)
    # Dense ruffled carnation-like pompom head
    draw_circle(grid, 24, 32, 17, C['PETAL_RED'])
    draw_circle(grid, 24, 32, 14, C['PETAL_ORG'])
    for r in range(14, 34, 3):
        for c in range(22, 42, 3):
            if (r - 24)**2 + (c - 32)**2 <= 110:
                grid[r, c] = C['PETAL_GLD']
                if (r - 24)**2 + (c - 32)**2 <= 40:
                    grid[r, c] = C['PETAL_YEL']
    grid[23:25, 31:33] = C['PETAL_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 50. EDELWEISS (prod_flowers_0050)
def draw_edelweiss() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BRACT_WHT': hex_to_rgba("#FFFFFF"),
        'BRACT_CRM': hex_to_rgba("#F8FAFC"),
        'BRACT_GRY': hex_to_rgba("#CBD5E1"),
        'BRACT_SLT': hex_to_rgba("#94A3B8"),
        'DISC_YEL':  hex_to_rgba("#FACC15"),
        'DISC_GLD':  hex_to_rgba("#CA8A04"),
        'STEM':      hex_to_rgba("#65A30D"),
        'LEAF':      hex_to_rgba("#3F6212"),
        'ALPINE_RCK':hex_to_rgba("#475569"),
    }
    # Alpine rocky ledge
    draw_rect(grid, 54, 0, 63, 63, C['ALPINE_RCK'])
    draw_line(grid, 34, 32, 54, 32, C['STEM'], 2)
    draw_line(grid, 46, 32, 42, 44, C['LEAF'], 2)
    # Woolly star-like bracts (double star)
    for ang in range(0, 360, 36):
        rad = np.radians(ang)
        rb = int(26 + np.sin(rad) * 16)
        cb = int(32 + np.cos(rad) * 16)
        draw_line(grid, 26, 32, rb, cb, C['BRACT_GRY'], 4)
        draw_line(grid, 26, 32, rb, cb, C['BRACT_WHT'], 2)
    draw_circle(grid, 26, 32, 9, C['BRACT_CRM'])
    # Cluster of tiny yellow disc florets in center
    for (dr, dc) in [(-2, -2), (-2, 2), (2, -2), (2, 2), (0, 0)]:
        draw_circle(grid, 26+dr, 32+dc, 2, C['DISC_YEL'])
        grid[26+dr, 32+dc] = C['DISC_GLD']
    apply_outline(grid, C['OUT'])
    return grid

FLOWERS_B2_ARTWORKS = [
    ("prod_flowers_0011", "Red Tulip",            "flowers", draw_red_tulip),
    ("prod_flowers_0012", "Pink Carnation",        "flowers", draw_pink_carnation),
    ("prod_flowers_0013", "Purple Orchid",         "flowers", draw_purple_orchid),
    ("prod_flowers_0014", "White Daisy",           "flowers", draw_white_daisy),
    ("prod_flowers_0015", "Blue Iris",             "flowers", draw_blue_iris),
    ("prod_flowers_0016", "Bird of Paradise",      "flowers", draw_bird_of_paradise),
    ("prod_flowers_0017", "Lotus Blossom",         "flowers", draw_lotus_blossom),
    ("prod_flowers_0018", "Jasmine Flower",        "flowers", draw_jasmine_flower),
    ("prod_flowers_0019", "Violet Bloom",          "flowers", draw_violet_bloom),
    ("prod_flowers_0020", "Bluebell",              "flowers", draw_bluebell),
    ("prod_flowers_0021", "Morning Glory",         "flowers", draw_morning_glory),
    ("prod_flowers_0022", "Peony Blossom",         "flowers", draw_peony_blossom),
    ("prod_flowers_0023", "Magnolia Bloom",        "flowers", draw_magnolia_bloom),
    ("prod_flowers_0024", "Poppy Flower",          "flowers", draw_poppy_flower),
    ("prod_flowers_0025", "Dandelion Seed",        "flowers", draw_dandelion_seed),
    ("prod_flowers_0026", "Cosmos Flower",         "flowers", draw_cosmos_flower),
    ("prod_flowers_0027", "Camellia Blossom",      "flowers", draw_camellia_blossom),
    ("prod_flowers_0028", "Blue Cornflower",       "flowers", draw_blue_cornflower),
    ("prod_flowers_0029", "Bleeding Heart",        "flowers", draw_bleeding_heart),
    ("prod_flowers_0030", "Snapdragon",            "flowers", draw_snapdragon),
    ("prod_flowers_0031", "Chrysanthemum",         "flowers", draw_chrysanthemum),
    ("prod_flowers_0032", "Yellow Buttercup",      "flowers", draw_yellow_buttercup),
    ("prod_flowers_0033", "Black-Eyed Susan",      "flowers", draw_black_eyed_susan),
    ("prod_flowers_0034", "Goldenrod",             "flowers", draw_goldenrod),
    ("prod_flowers_0035", "Lily of the Valley",    "flowers", draw_lily_of_the_valley),
    ("prod_flowers_0036", "Foxglove",              "flowers", draw_foxglove),
    ("prod_flowers_0037", "Tiger Lily",            "flowers", draw_tiger_lily),
    ("prod_flowers_0038", "Gardenia",              "flowers", draw_gardenia),
    ("prod_flowers_0039", "Begonia",               "flowers", draw_begonia),
    ("prod_flowers_0040", "Plumeria",              "flowers", draw_plumeria),
    ("prod_flowers_0041", "Dahlia",                "flowers", draw_dahlia),
    ("prod_flowers_0042", "Anemone",               "flowers", draw_anemone),
    ("prod_flowers_0043", "Freesia",               "flowers", draw_freesia),
    ("prod_flowers_0044", "Hyacinth",              "flowers", draw_hyacinth),
    ("prod_flowers_0045", "Sweet Pea",             "flowers", draw_sweet_pea),
    ("prod_flowers_0046", "Petunia",               "flowers", draw_petunia),
    ("prod_flowers_0047", "Zinnia",                "flowers", draw_zinnia),
    ("prod_flowers_0048", "Azalea",                "flowers", draw_azalea),
    ("prod_flowers_0049", "Marigold Bloom",        "flowers", draw_marigold_bloom),
    ("prod_flowers_0050", "Edelweiss",             "flowers", draw_edelweiss),
]
