"""
Animals category artwork generators (prod_animals_0001 to prod_animals_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. SHIBA INU (prod_animals_0001)
def draw_shiba_inu() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT': hex_to_rgba("#2B1E16"),
        'WHT': hex_to_rgba("#FFFFFF"),
        'CRM': hex_to_rgba("#F6EDE0"),
        'SHD_W': hex_to_rgba("#D8C8B5"),
        'G_BRT': hex_to_rgba("#E89642"),
        'G_MID': hex_to_rgba("#C96F22"),
        'G_DRK': hex_to_rgba("#9C4810"),
        'G_DEP': hex_to_rgba("#6B2C0B"),
        'BLUSH': hex_to_rgba("#E86565"),
        'TONGUE': hex_to_rgba("#C23B3B"),
        'RED': hex_to_rgba("#D32F2F"),
        'RED_D': hex_to_rgba("#8B1A1A"),
        'GOLD': hex_to_rgba("#FFD700"),
        'GOLD_D': hex_to_rgba("#C99A00"),
    }
    for r in range(64):
        for c in range(64):
            in_left_ear = (r >= 10 and r <= 28 and c >= 14 and c <= 27 and (28 - r) >= (c - 14) * 1.3 and (28 - r) >= (27 - c) * 0.9)
            in_right_ear = (r >= 10 and r <= 28 and c >= 37 and c <= 50 and (28 - r) >= (50 - c) * 1.3 and (28 - r) >= (c - 37) * 0.9)
            dr = (r - 36) / 20.0
            dc = (c - 32) / 22.0
            in_head = (dr*dr + dc*dc <= 1.0)
            in_chest = (r >= 48 and r <= 60 and abs(c - 32) <= (r - 30))
            if in_left_ear or in_right_ear or in_head or in_chest:
                grid[r, c] = C['G_MID']

    for r in range(12, 27):
        for c in range(16, 25):
            if (26 - r) >= (c - 16) * 1.3 and (26 - r) >= (24 - c):
                grid[r, c] = C['CRM'] if c != 20 else C['SHD_W']
    for r in range(12, 27):
        for c in range(39, 48):
            if (26 - r) >= (48 - c) * 1.3 and (26 - r) >= (c - 39):
                grid[r, c] = C['CRM'] if c != 43 else C['SHD_W']

    for r in range(20, 48):
        for c in range(14, 51):
            if grid[r, c, 3] > 0 and grid[r, c, 0] == C['G_MID'][0]:
                if r < 28: grid[r, c] = C['G_BRT']
                elif c < 18 or c > 46 or r > 44: grid[r, c] = C['G_DRK']
                elif r > 40: grid[r, c] = C['G_DEP']

    for r in range(32, 54):
        for c in range(16, 48):
            dr = (r - 42) / 9.0
            dc_l = (c - 26) / 9.0
            dc_r = (c - 38) / 9.0
            if (dr*dr + dc_l*dc_l <= 1.0) or (dr*dr + dc_r*dc_r <= 1.0) or (r >= 38 and r <= 52 and abs(c - 32) <= 10):
                grid[r, c] = C['SHD_W'] if (r >= 48 or (abs(c - 32) > 8 and r >= 42)) else C['CRM']

    for r in range(27, 30):
        for c in range(23, 27): grid[r, c] = C['CRM']
        for c in range(37, 41): grid[r, c] = C['CRM']

    for r in range(32, 36):
        for c in range(22, 26): grid[r, c] = C['OUT']
        for c in range(38, 42): grid[r, c] = C['OUT']
    grid[32, 23] = C['WHT']
    grid[32, 39] = C['WHT']

    for r in range(38, 41):
        for c in range(18, 22): grid[r, c] = C['BLUSH']
        for c in range(42, 46): grid[r, c] = C['BLUSH']

    for r in range(38, 41):
        for c in range(30, 35): grid[r, c] = C['OUT']
    grid[38, 32] = C['SHD_W']
    for r in range(41, 45): grid[r, 32] = C['OUT']
    grid[44, 30:35] = C['OUT']

    for r in range(45, 49):
        for c in range(30, 35): grid[r, c] = C['TONGUE']
    grid[48, 31:34] = C['OUT']

    for r in range(53, 57):
        for c in range(19, 45):
            dr = (c - 32) / 14.0
            if r - (dr*dr*1.5) >= 53:
                grid[r, c] = C['RED'] if r == 54 else C['RED_D']

    for r in range(56, 61):
        for c in range(30, 35):
            if (r - 58)**2 + (c - 32)**2 <= 5:
                grid[r, c] = C['GOLD'] if r <= 58 else C['GOLD_D']
    grid[59, 32] = C['OUT']
    apply_outline(grid, C['OUT'])
    return grid

# 2. RED PANDA (prod_animals_0002)
def draw_red_panda() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT': hex_to_rgba("#1C1514"),
        'WHT': hex_to_rgba("#FFFFFF"),
        'CRM': hex_to_rgba("#E8DEC8"),
        'RED_L': hex_to_rgba("#D85A2A"),
        'RED_M': hex_to_rgba("#B33E18"),
        'RED_D': hex_to_rgba("#7A220C"),
        'CHAR': hex_to_rgba("#332B2B"),
        'PINK': hex_to_rgba("#EAA0A0"),
        'BAM_L': hex_to_rgba("#68BB59"),
        'BAM_M': hex_to_rgba("#3B8E2D"),
        'BAM_D': hex_to_rgba("#1E5616"),
    }
    for r in range(64):
        for c in range(64):
            in_l_ear = ((r - 18)**2 + (c - 20)**2 <= 55) and r < 24
            in_r_ear = ((r - 18)**2 + (c - 44)**2 <= 55) and r < 24
            dr = (r - 30) / 16.0
            dc = (c - 32) / 20.0
            if in_l_ear or in_r_ear: grid[r, c] = C['WHT']
            elif (dr*dr + dc*dc <= 1.0): grid[r, c] = C['RED_M']

    for r in range(12, 22):
        for c in range(16, 24):
            if (r - 18)**2 + (c - 20)**2 <= 25: grid[r, c] = C['RED_D']
        for c in range(40, 48):
            if (r - 18)**2 + (c - 44)**2 <= 25: grid[r, c] = C['RED_D']

    for r in range(16, 32):
        for c in range(22, 42):
            if grid[r, c, 3] > 0 and grid[r, c, 0] == C['RED_M'][0]:
                if r < 24: grid[r, c] = C['RED_L']
                elif r > 28 and abs(c - 32) > 6: grid[r, c] = C['RED_D']

    for r in range(28, 44):
        for c in range(20, 44):
            if r >= 34 and abs(c - 32) <= 7: grid[r, c] = C['WHT']
            if r >= 26 and r <= 29 and (abs(c - 24) <= 2 or abs(c - 40) <= 2): grid[r, c] = C['WHT']
            if r >= 32 and r <= 42 and (c <= 21 or c >= 43) and grid[r, c, 3] > 0: grid[r, c] = C['WHT']

    for r in range(30, 42):
        for c in range(23, 28):
            if r >= 32 and (r - 33)**2 + (c - 26)**2 <= 6 or (r > 35 and c == 26): grid[r, c] = C['RED_D']
        for c in range(36, 41):
            if r >= 32 and (r - 33)**2 + (c - 38)**2 <= 6 or (r > 35 and c == 38): grid[r, c] = C['RED_D']

    for r in range(32, 35):
        grid[r, 25:27] = C['OUT']
        grid[r, 37:39] = C['OUT']
    grid[32, 25] = C['WHT']
    grid[32, 37] = C['WHT']

    grid[35:38, 31:34] = C['OUT']
    grid[35, 32] = C['PINK']
    grid[38, 32] = C['OUT']
    grid[39, 31] = C['OUT']
    grid[39, 33] = C['OUT']

    for r in range(48, 54):
        for c in range(4, 60):
            grid[r, c] = C['BAM_L'] if r == 48 else (C['BAM_D'] if r == 53 or c in [18, 36, 52] else C['BAM_M'])

    for r in range(44, 50):
        for c in range(20, 27):
            if (r - 47)**2 + (c - 23)**2 <= 8: grid[r, c] = C['CHAR']
        for c in range(37, 44):
            if (r - 47)**2 + (c - 41)**2 <= 8: grid[r, c] = C['CHAR']

    apply_outline(grid, C['OUT'])
    return grid

# 3. GOLDEN RETRIEVER (prod_animals_0003)
def draw_golden_retriever() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT': hex_to_rgba("#26170D"),
        'WHT': hex_to_rgba("#FFFFFF"),
        'GLD_LGT': hex_to_rgba("#FED7AA"),
        'GLD_BRT': hex_to_rgba("#FDBA74"),
        'GLD_MID': hex_to_rgba("#FB923C"),
        'GLD_DRK': hex_to_rgba("#EA580C"),
        'GLD_DEP': hex_to_rgba("#9A3412"),
        'NOSE': hex_to_rgba("#1F130B"),
        'TONGUE': hex_to_rgba("#F43F5E"),
        'TONGUE_D': hex_to_rgba("#BE123C"),
        'EYE': hex_to_rgba("#451A03"),
        'COLLAR': hex_to_rgba("#0284C7"),
        'TAG': hex_to_rgba("#FACC15")
    }
    # Head & Floppy Ears
    # Head centered at (32, 32), radius 18
    draw_ellipse(grid, 34, 32, 18, 20, C['GLD_MID'])
    # Floppy Ears hanging on left (16..42, 10..22) and right (16..42, 42..54)
    draw_ellipse(grid, 30, 16, 15, 7, C['GLD_DRK'])
    draw_ellipse(grid, 30, 48, 15, 7, C['GLD_DRK'])
    # Forehead highlights
    draw_ellipse(grid, 25, 32, 10, 12, C['GLD_BRT'])
    draw_ellipse(grid, 22, 32, 6, 7, C['GLD_LGT'])
    # Soft muzzle
    draw_ellipse(grid, 40, 32, 11, 14, C['GLD_BRT'])
    draw_ellipse(grid, 42, 32, 8, 11, C['GLD_LGT'])
    # Kind dark eyes (r=28..31, c=24..27 and c=37..40)
    draw_ellipse(grid, 29, 25, 3, 3, C['EYE'])
    draw_ellipse(grid, 29, 39, 3, 3, C['EYE'])
    grid[28, 25] = C['WHT']
    grid[28, 39] = C['WHT']
    # Big friendly black nose
    draw_ellipse(grid, 37, 32, 4, 6, C['NOSE'])
    grid[36, 32] = C['GLD_LGT']
    # Mouth line
    grid[41:45, 32] = C['OUT']
    grid[44, 28:36] = C['OUT']
    # Happy pink tongue
    draw_ellipse(grid, 48, 32, 6, 5, C['TONGUE'])
    grid[47:51, 32] = C['TONGUE_D']
    # Blue Collar & Tag
    draw_ellipse(grid, 55, 32, 4, 18, C['COLLAR'])
    draw_ellipse(grid, 58, 32, 3, 3, C['TAG'])
    apply_outline(grid, C['OUT'])
    return grid

# 4. CHAMELEON (prod_animals_0004)
def draw_chameleon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT': hex_to_rgba("#062E1A"),
        'TURQ_L': hex_to_rgba("#2DD4BF"),
        'TURQ_M': hex_to_rgba("#0D9488"),
        'LIME_L': hex_to_rgba("#A3E635"),
        'LIME_M': hex_to_rgba("#65A30D"),
        'YELLOW': hex_to_rgba("#FDE047"),
        'ORANGE': hex_to_rgba("#FB923C"),
        'EYE_BL': hex_to_rgba("#0284C7"),
        'EYE_PUP': hex_to_rgba("#0F172A"),
        'WHT': hex_to_rgba("#FFFFFF"),
        'BARK_L': hex_to_rgba("#A8A29E"),
        'BARK_M': hex_to_rgba("#78716C"),
        'BARK_D': hex_to_rgba("#44403C")
    }
    # Diagonal branch from bottom-left (54, 4) to mid-right (38, 60)
    for c in range(64):
        br = int(54 - c * 0.25)
        for dr in range(-3, 4):
            if 0 <= br+dr < 64:
                grid[br+dr, c] = C['BARK_L'] if dr < -1 else (C['BARK_D'] if dr > 1 else C['BARK_M'])

    # Chameleon body: curved oval centered at (34, 30), r_r=12, r_c=16
    draw_ellipse(grid, 34, 30, 12, 16, C['LIME_M'])
    draw_ellipse(grid, 32, 30, 9, 14, C['TURQ_L'])
    # Spine ridge dots
    for sc in range(18, 44, 4):
        grid[22, sc] = C['YELLOW']
        grid[23, sc] = C['ORANGE']

    # Curled Tail on left (spiral at r=36..48, c=10..22)
    for deg in range(0, 360, 15):
        rad = np.radians(deg)
        tr = int(40 + np.sin(rad) * 8)
        tc = int(14 + np.cos(rad) * 6)
        if 0 <= tr < 64 and 0 <= tc < 64:
            draw_ellipse(grid, tr, tc, 3, 3, C['TURQ_M'])
    grid[40, 14] = C['LIME_L']

    # Head (facing right at r=28..38, c=38..52)
    draw_ellipse(grid, 32, 44, 9, 10, C['LIME_L'])
    # Snout
    draw_rect(grid, 33, 48, 36, 54, C['LIME_M'])
    # Swiveling turret eye
    draw_ellipse(grid, 29, 44, 6, 6, C['TURQ_L'])
    draw_ellipse(grid, 29, 44, 4, 4, C['EYE_BL'])
    draw_ellipse(grid, 29, 45, 2, 2, C['EYE_PUP'])
    grid[28, 44] = C['WHT']

    # Zygodactylous feet gripping branch
    draw_ellipse(grid, 46, 26, 4, 4, C['LIME_M'])
    draw_ellipse(grid, 43, 38, 4, 4, C['LIME_M'])

    apply_outline(grid, C['OUT'])
    return grid

# 5. BARN OWL (prod_animals_0005)
def draw_barn_owl() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT': hex_to_rgba("#1C1917"),
        'MOON': hex_to_rgba("#FEF08A"),
        'MOON_S': hex_to_rgba("#EAB308"),
        'WHT': hex_to_rgba("#FAFAF9"),
        'HEART_F': hex_to_rgba("#F5F5F4"),
        'BUFF_L': hex_to_rgba("#FDE68A"),
        'BUFF_M': hex_to_rgba("#D97706"),
        'BUFF_D': hex_to_rgba("#92400E"),
        'EYE_DK': hex_to_rgba("#292524"),
        'BEAK': hex_to_rgba("#CA8A04"),
        'BRANCH': hex_to_rgba("#57534E"),
        'BRANCH_D': hex_to_rgba("#292524"),
        'LEAF': hex_to_rgba("#15803D")
    }
    # Glowing full moon backdrop centered at (24, 42), radius 16
    draw_ellipse(grid, 24, 42, 16, 16, C['MOON'])
    draw_ellipse(grid, 26, 44, 13, 13, C['MOON_S'])

    # Owl Body (oval centered at r=38, c=28)
    draw_ellipse(grid, 40, 28, 16, 12, C['BUFF_M'])
    # Wing fold on left
    draw_ellipse(grid, 38, 22, 14, 6, C['BUFF_D'])
    # White speckled chest
    draw_ellipse(grid, 42, 30, 12, 8, C['WHT'])
    for r, c in [(36,28), (40,32), (44,28), (46,31), (38,34)]:
        grid[r, c] = C['BUFF_D']

    # Iconic Heart-Shaped Face Mask (r=20..34, c=20..38)
    # Double ellipse top
    draw_ellipse(grid, 25, 25, 6, 5, C['HEART_F'])
    draw_ellipse(grid, 25, 33, 6, 5, C['HEART_F'])
    draw_ellipse(grid, 28, 29, 6, 7, C['HEART_F'])
    # Face rim
    for r in range(18, 35):
        for c in range(19, 39):
            if grid[r, c, 3] > 0 and grid[r, c, 0] == C['HEART_F'][0]:
                if abs(c - 29) >= 7 or r <= 20 or (r >= 31 and abs(c - 29) >= 4):
                    grid[r, c] = C['BUFF_M']

    # Big dark eyes
    draw_ellipse(grid, 25, 25, 3, 3, C['EYE_DK'])
    draw_ellipse(grid, 25, 33, 3, 3, C['EYE_DK'])
    grid[24, 25] = C['WHT']
    grid[24, 33] = C['WHT']
    # Small hooked beak
    grid[28:31, 29] = C['BEAK']

    # Branch perch at bottom (r=52..56, c=10..54)
    draw_rect(grid, 52, 10, 56, 54, C['BRANCH'])
    grid[56, 10:55] = C['BRANCH_D']
    # Claws gripping branch
    grid[51:53, 24:27] = C['BEAK']
    grid[51:53, 31:34] = C['BEAK']

    apply_outline(grid, C['OUT'])
    return grid

# 6. KOALA (prod_animals_0006)
def draw_koala() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1E293B"),
        'BRANCH_L': hex_to_rgba("#A16207"),
        'BRANCH_D': hex_to_rgba("#582E0B"),
        'LEAF_L':   hex_to_rgba("#86EFAC"),
        'LEAF_M':   hex_to_rgba("#22C55E"),
        'LEAF_D':   hex_to_rgba("#15803D"),
        'FUR_L':    hex_to_rgba("#E2E8F0"),
        'FUR_M':    hex_to_rgba("#94A3B8"),
        'FUR_D':    hex_to_rgba("#64748B"),
        'EAR_WHT':  hex_to_rgba("#FFFFFF"),
        'NOSE_BLK': hex_to_rgba("#0F172A"),
        'EYE_BLK':  hex_to_rgba("#020617"),
        'EYE_SPEC': hex_to_rgba("#FFFFFF")
    }
    # Diagonal Eucalyptus branch from (60, 14) to (6, 54)
    for r in range(8, 62):
        c_br = int(14 + (60 - r) * 0.72)
        draw_rect(grid, r, c_br - 3, r, c_br + 4, C['BRANCH_D'])
        grid[r, c_br - 1:c_br + 2] = C['BRANCH_L']

    # Eucalyptus Leaves at top-right (r=4..24, c=40..60)
    for cr, cc in [(8, 52), (14, 56), (18, 48), (24, 54)]:
        draw_ellipse(grid, cr, cc, 4, 3, C['LEAF_M'])
        grid[cr, cc] = C['LEAF_L']
        grid[cr+2, cc+1] = C['LEAF_D']

    # Koala Body hugging branch (centered around r=36, c=30)
    draw_ellipse(grid, 38, 30, 14, 12, C['FUR_M'])
    grid[32:46, 26:34] = C['FUR_L']
    grid[42:50, 22:36] = C['FUR_D']

    # Big Fuzzy Ears (Left ear r=18, c=16; Right ear r=18, c=42)
    draw_ellipse(grid, 18, 16, 7, 7, C['FUR_M'])
    draw_ellipse(grid, 18, 16, 4, 4, C['EAR_WHT'])
    draw_ellipse(grid, 18, 42, 7, 7, C['FUR_M'])
    draw_ellipse(grid, 18, 42, 4, 4, C['EAR_WHT'])

    # Large Round Head (centered r=26, c=29, rad=12)
    draw_ellipse(grid, 26, 29, 11, 13, C['FUR_M'])
    grid[22:30, 24:34] = C['FUR_L']

    # Big iconic oval leathery nose (r=24..34, c=26..32)
    draw_ellipse(grid, 28, 29, 5, 4, C['NOSE_BLK'])
    grid[26, 28] = C['FUR_L'] # subtle specular sheen

    # Cute dark beady eyes (r=24, c=21 and r=24, c=37)
    draw_ellipse(grid, 24, 21, 2, 2, C['EYE_BLK'])
    grid[23, 21] = C['EYE_SPEC']
    draw_ellipse(grid, 24, 37, 2, 2, C['EYE_BLK'])
    grid[23, 37] = C['EYE_SPEC']

    # Paws gripping branch (r=30, c=38 and r=44, c=38)
    draw_ellipse(grid, 30, 36, 3, 3, C['FUR_D'])
    draw_ellipse(grid, 44, 34, 3, 3, C['FUR_D'])

    apply_outline(grid, C['OUT'])
    return grid

# 7. EMPEROR PENGUIN (prod_animals_0007)
def draw_emperor_penguin() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'ICE_W':     hex_to_rgba("#F8FAFC"),
        'ICE_M':     hex_to_rgba("#BAE6FD"),
        'ICE_D':     hex_to_rgba("#38BDF8"),
        'SEA_D':     hex_to_rgba("#0369A1"),
        'BLK_FUR':   hex_to_rgba("#1E293B"),
        'WHT_CHEST': hex_to_rgba("#FFFFFF"),
        'CRM_BELLY': hex_to_rgba("#FEF9C3"),
        'GOLD_NECK': hex_to_rgba("#FACC15"),
        'ORANGE_BK': hex_to_rgba("#FB923C"),
        'BEAK_BLK':  hex_to_rgba("#020617"),
        'FOOT':      hex_to_rgba("#334155"),
        'CHICK_GRY': hex_to_rgba("#94A3B8"),
        'GLACIER_D': hex_to_rgba("#0284C7")
    }
    # Distant glacier peak on top-right (r=16..46, c=48..62)
    for r in range(16, 46):
        w = int((r - 16) * 0.45)
        draw_rect(grid, r, 62 - w, r, 62, C['ICE_M'])
        grid[r, 62 - w] = C['GLACIER_D']

    # Soft polar sky cloud on top-left (r=8..14, c=8..24)
    draw_ellipse(grid, 10, 16, 4, 8, C['ICE_W'])

    # Ice Floe base at bottom (r=52..62, c=10..54)
    draw_ellipse(grid, 56, 32, 6, 22, C['ICE_W'])
    grid[56:62, 12:53] = C['ICE_M']
    grid[59:62, 14:50] = C['ICE_D']

    # Deep Antarctic Ocean waterline (r=58..62, c=4..60)
    grid[60:63, 4:14] = C['SEA_D']
    grid[60:63, 50:60] = C['SEA_D']

    # Emperor Penguin Adult Body (r=18..54, c=20..44)
    # Outer black mantle & flippers
    for r in range(18, 53):
        t = (r - 18) / 35.0
        hw = int(7 + t * 5) if r <= 38 else int(12 - (r - 38) * 0.3)
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['BLK_FUR'])

    # Pure White & Cream Belly (r=26..50, c=26..38)
    for r in range(26, 51):
        hw = int(4 + (r - 26) * 0.2) if r <= 42 else int(7 - (r - 42) * 0.4)
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['WHT_CHEST'])
        if r <= 34: grid[r, 32 - hw:32 + hw + 1] = C['CRM_BELLY']

    # Golden-Yellow Neck Patches on sides of neck (r=20..28)
    grid[21:28, 23:26] = C['GOLD_NECK']
    grid[21:28, 38:41] = C['GOLD_NECK']
    grid[24:28, 22] = C['ORANGE_BK']
    grid[24:28, 42] = C['ORANGE_BK']

    # Black Head (r=8..22, c=25..39)
    draw_ellipse(grid, 15, 32, 7, 7, C['BLK_FUR'])

    # Long Slender Beak pointing slightly right (r=14..18, c=36..46)
    for c in range(36, 45):
        grid[16, c] = C['BEAK_BLK']
        grid[17, c] = C['ORANGE_BK'] if c < 43 else C['BEAK_BLK']

    # Eye (r=14, c=33)
    grid[14, 33] = C['BEAK_BLK']
    grid[13, 33] = C['WHT_CHEST']

    # Left and Right Flippers angled back (r=28..46, c=17..24 and c=40..47)
    for r in range(28, 46):
        grid[r, 19 + (r - 28) // 5] = C['BLK_FUR']
        grid[r, 44 - (r - 28) // 5] = C['BLK_FUR']

    # Webbed Feet on ice (r=51..54, c=26..38)
    draw_rect(grid, 51, 26, 53, 29, C['FOOT'])
    draw_rect(grid, 51, 35, 53, 38, C['FOOT'])

    # Fluffy Baby Penguin Chick standing next to parent on left (r=38..52, c=12..22)
    draw_ellipse(grid, 46, 16, 6, 5, C['CHICK_GRY'])
    draw_ellipse(grid, 41, 16, 3, 3, C['BLK_FUR'])
    draw_ellipse(grid, 42, 17, 1, 1, C['WHT_CHEST'])
    grid[42, 19] = C['ORANGE_BK'] # tiny chick beak
    grid[51:53, 14:18] = C['FOOT']

    apply_outline(grid, C['OUT'])
    return grid

# 8. SEA TURTLE (prod_animals_0008)
def draw_sea_turtle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#064E3B"),
        'SHELL_L':  hex_to_rgba("#F59E0B"),
        'SHELL_M':  hex_to_rgba("#D97706"),
        'SHELL_D':  hex_to_rgba("#78350F"),
        'SHELL_DK': hex_to_rgba("#451A03"),
        'SKIN_L':   hex_to_rgba("#A7F3D0"),
        'SKIN_M':   hex_to_rgba("#10B981"),
        'SKIN_D':   hex_to_rgba("#047857"),
        'BUBBLE':   hex_to_rgba("#E0F2FE"),
        'EYE_BLK':  hex_to_rgba("#020617")
    }
    # Large Oval Shell Carapace angled diagonally (center r=34, c=32, rad_r=13, rad_c=16)
    draw_ellipse(grid, 34, 32, 13, 16, C['SHELL_M'])
    draw_ellipse(grid, 34, 32, 11, 14, C['SHELL_L'])

    # Hexagonal Scute Pattern on Shell
    # Central vertebral scutes
    for cr in [28, 34, 40]:
        draw_rect(grid, cr - 2, 29, cr + 2, 35, C['SHELL_D'])
        grid[cr, 31:34] = C['SHELL_L']
    # Lateral scutes
    grid[28:40, 22:27] = C['SHELL_D']
    grid[28:40, 37:42] = C['SHELL_D']
    # Shell dark rim
    for deg in range(0, 360, 15):
        rad = np.radians(deg)
        rr = int(34 + np.sin(rad) * 12)
        rc = int(32 + np.cos(rad) * 15)
        if 0 <= rr < 64 and 0 <= rc < 64:
            grid[rr, rc] = C['SHELL_DK']

    # Turtle Head swimming forward top-right (r=12..24, c=42..54)
    draw_ellipse(grid, 18, 48, 6, 6, C['SKIN_M'])
    grid[16:20, 46:50] = C['SKIN_L']
    # Dark eye
    grid[17, 50] = C['EYE_BLK']
    grid[16, 50] = C['BUBBLE']

    # Long Front Flippers gliding
    # Right top flipper (r=14..28, c=24..42)
    for r in range(16, 28):
        c_f = int(24 + (28 - r) * 1.5)
        draw_rect(grid, r, c_f - 3, r, c_f + 3, C['SKIN_M'])
        grid[r, c_f] = C['SKIN_L']
    # Left front flipper (r=28..46, c=42..58)
    for r in range(30, 46):
        c_f = int(44 + (r - 30) * 0.9)
        draw_rect(grid, r, c_f - 3, r, c_f + 3, C['SKIN_M'])
        grid[r, c_f] = C['SKIN_L']

    # Rear Back Flippers (r=44..54, c=18..34)
    draw_ellipse(grid, 48, 22, 5, 4, C['SKIN_D'])
    draw_ellipse(grid, 48, 38, 5, 4, C['SKIN_D'])

    # Little swimming water bubbles trailing behind (r=48..60, c=6..18)
    for br, bc, sz in [(52, 12, 2), (58, 8, 1), (46, 16, 2), (60, 18, 1)]:
        draw_ellipse(grid, br, bc, sz, sz, C['BUBBLE'])

    apply_outline(grid, C['OUT'])
    return grid

# 9. RED FOX (prod_animals_0009)
def draw_red_fox() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'FOX_RED':  hex_to_rgba("#EA580C"),
        'FOX_L':    hex_to_rgba("#F97316"),
        'FOX_D':    hex_to_rgba("#9A3412"),
        'WHT_CHEST':hex_to_rgba("#FFFFFF"),
        'CRM_CHEST':hex_to_rgba("#FEF3C7"),
        'EAR_BLK':  hex_to_rgba("#0F172A"),
        'NOSE_BLK': hex_to_rgba("#020617"),
        'EYE_AMB':  hex_to_rgba("#F59E0B")
    }
    # Sitting Fox Body (r=32..56, c=20..46)
    draw_ellipse(grid, 44, 32, 12, 11, C['FOX_RED'])
    grid[36:52, 24:36] = C['FOX_L']

    # Bushy Fox Tail curling to the left (r=38..56, c=8..28)
    for deg in range(0, 180, 15):
        rad = np.radians(deg)
        tr = int(48 + np.sin(rad) * 6)
        tc = int(18 + np.cos(rad) * 8)
        draw_ellipse(grid, tr, tc, 6, 6, C['FOX_RED'])
        grid[tr, tc] = C['FOX_D']

    # Fluffy White Tail Tip (r=36..46, c=8..16)
    draw_ellipse(grid, 40, 12, 5, 5, C['WHT_CHEST'])

    # White Chest Bib & Neck Ruff (r=28..44, c=26..38)
    draw_ellipse(grid, 36, 32, 7, 5, C['WHT_CHEST'])
    grid[34:40, 30:34] = C['CRM_CHEST']

    # Fox Head facing 3/4 right (centered r=20, c=34)
    # Triangular cheeks
    for r in range(16, 28):
        hw = int((r - 16) * 1.1)
        draw_rect(grid, r, 34 - hw, r, 34 + hw, C['FOX_RED'])
        if r >= 22:
            grid[r, 34 - hw:34 - hw + 4] = C['WHT_CHEST']
            grid[r, 34 + hw - 4:34 + hw + 1] = C['WHT_CHEST']

    # Pointed Fox Ears (Left r=6..18, c=24..30; Right r=6..18, c=38..44)
    for r in range(6, 18):
        grid[r, int(26 + (r - 6) * 0.4)] = C['EAR_BLK']
        grid[r, int(24 + (r - 6) * 0.4)] = C['FOX_RED']
        grid[r, int(42 - (r - 6) * 0.4)] = C['EAR_BLK']
        grid[r, int(44 - (r - 6) * 0.4)] = C['FOX_RED']
    # White inner ear fluff
    grid[12:16, 27] = C['WHT_CHEST']
    grid[12:16, 41] = C['WHT_CHEST']

    # Snout & Nose (r=24..28, c=36..44)
    draw_rect(grid, 25, 36, 27, 43, C['FOX_L'])
    grid[26:28, 42:44] = C['NOSE_BLK']

    # Amber Eyes (r=20, c=30 and r=20, c=38)
    grid[20, 30] = C['EYE_AMB']
    grid[21, 30] = C['NOSE_BLK']
    grid[20, 38] = C['EYE_AMB']
    grid[21, 38] = C['NOSE_BLK']

    # Black Stocking Paws at bottom (r=52..58, c=28..38)
    draw_rect(grid, 54, 28, 57, 31, C['EAR_BLK'])
    draw_rect(grid, 54, 34, 57, 37, C['EAR_BLK'])

    apply_outline(grid, C['OUT'])
    return grid

# 10. TREE FROG (prod_animals_0010)
def draw_tree_frog() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#052E16"),
        'LEAF_L':   hex_to_rgba("#4ADE80"),
        'LEAF_M':   hex_to_rgba("#16A34A"),
        'LEAF_D':   hex_to_rgba("#14532D"),
        'FROG_L':   hex_to_rgba("#86EFAC"),
        'FROG_M':   hex_to_rgba("#22C55E"),
        'FROG_D':   hex_to_rgba("#15803D"),
        'BLUE_FL':  hex_to_rgba("#2563EB"),
        'YEL_FL':   hex_to_rgba("#FACC15"),
        'RED_EYE':  hex_to_rgba("#DC2626"),
        'PUPIL':    hex_to_rgba("#000000"),
        'SPEC':     hex_to_rgba("#FFFFFF"),
        'TOE_OR':   hex_to_rgba("#EA580C")
    }
    # Large Tropical Monstera Leaf in background (r=32..62, c=4..60)
    draw_ellipse(grid, 50, 32, 11, 26, C['LEAF_M'])
    grid[52:62, 8:56] = C['LEAF_D']
    grid[42:50, 12:52] = C['LEAF_L']
    # Leaf veins
    for c in range(10, 55, 6):
        grid[46:58, c] = C['LEAF_D']

    # Frog Body perched on leaf (r=26..48, c=22..44)
    draw_ellipse(grid, 36, 32, 10, 11, C['FROG_M'])
    draw_ellipse(grid, 34, 32, 7, 8, C['FROG_L'])

    # Cobalt Blue & Yellow Ribbed Flanks (c=21..24 and c=40..43, r=32..44)
    for r in range(32, 44):
        grid[r, 22] = C['BLUE_FL'] if r % 2 == 0 else C['YEL_FL']
        grid[r, 42] = C['BLUE_FL'] if r % 2 == 0 else C['YEL_FL']

    # Frog Head (r=18..32, c=24..40)
    draw_ellipse(grid, 24, 32, 7, 9, C['FROG_M'])
    draw_ellipse(grid, 23, 32, 4, 6, C['FROG_L'])

    # Huge Scarlet Red Bulging Eyes (Left r=14, c=23; Right r=14, c=41, rad=5)
    draw_ellipse(grid, 15, 23, 5, 5, C['RED_EYE'])
    draw_ellipse(grid, 15, 41, 5, 5, C['RED_EYE'])
    # Vertical slit pupils
    grid[13:18, 23] = C['PUPIL']
    grid[13:18, 41] = C['PUPIL']
    # Eye specular glints
    grid[13, 21] = C['SPEC']
    grid[13, 39] = C['SPEC']

    # Limbs with Orange Suction Cup Toes
    # Front legs (r=36..46, c=14..24 and c=40..50)
    draw_ellipse(grid, 42, 18, 4, 3, C['FROG_M'])
    draw_ellipse(grid, 42, 46, 4, 3, C['FROG_M'])
    # Orange Suction Toes
    for tr, tc in [(44, 14), (46, 16), (46, 20), (44, 50), (46, 48), (46, 44)]:
        draw_ellipse(grid, tr, tc, 2, 2, C['TOE_OR'])

    apply_outline(grid, C['OUT'])
    return grid

ANIMALS_ARTWORKS = [
    ("prod_animals_0001", "Shiba Inu",         "animals", draw_shiba_inu),
    ("prod_animals_0002", "Red Panda",         "animals", draw_red_panda),
    ("prod_animals_0003", "Golden Retriever",  "animals", draw_golden_retriever),
    ("prod_animals_0004", "Chameleon",         "animals", draw_chameleon),
    ("prod_animals_0005", "Barn Owl",          "animals", draw_barn_owl),
    ("prod_animals_0006", "Koala",             "animals", draw_koala),
    ("prod_animals_0007", "Emperor Penguin",   "animals", draw_emperor_penguin),
    ("prod_animals_0008", "Sea Turtle",        "animals", draw_sea_turtle),
    ("prod_animals_0009", "Red Fox",           "animals", draw_red_fox),
    ("prod_animals_0010", "Tree Frog",         "animals", draw_tree_frog),
]
