"""
Flowers category artwork generators (prod_flowers_0001 to prod_flowers_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. CHERRY BLOSSOM (prod_flowers_0001)
def draw_cherry_blossom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':    hex_to_rgba("#2C1820"),
        'WHT':    hex_to_rgba("#FFFFFF"),
        'ROSE_P': hex_to_rgba("#FFE2EC"),
        'ROSE_M': hex_to_rgba("#FFB0C7"),
        'ROSE_D': hex_to_rgba("#EA5989"),
        'STAMEN': hex_to_rgba("#C2185B"),
        'POLLEN': hex_to_rgba("#FFCA28"),
        'BARK_L': hex_to_rgba("#8D6E63"),
        'BARK_M': hex_to_rgba("#5D4037"),
        'BARK_D': hex_to_rgba("#3E2723"),
        'LEAF_L': hex_to_rgba("#81C784"),
        'LEAF_D': hex_to_rgba("#388E3C"),
        'BUD_BL': hex_to_rgba("#F48FB1")
    }
    branch_points = [(8, 0), (12, 10), (18, 20), (25, 32), (32, 44), (40, 54), (46, 63)]
    for i in range(len(branch_points) - 1):
        r1, c1 = branch_points[i]
        r2, c2 = branch_points[i+1]
        steps = max(abs(r2 - r1), abs(c2 - c1)) * 2
        for s in range(steps + 1):
            t = s / steps
            r = int(r1 + t * (r2 - r1))
            c = int(c1 + t * (c2 - c1))
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    if dr*dr + dc*dc <= 4 and 0 <= r+dr < 64 and 0 <= c+dc < 64:
                        grid[r+dr, c+dc] = C['BARK_L'] if dr < 0 else (C['BARK_D'] if dr > 0 else C['BARK_M'])

    for r, c in [(20, 24), (21, 25), (22, 26), (23, 27), (24, 28), (36, 48), (35, 49), (34, 50)]:
        grid[r, c] = C['BARK_L']

    def draw_sakura(center_r, center_c, size):
        for angle_deg in range(0, 360, 72):
            rad = np.radians(angle_deg - 18)
            pr = center_r + int(np.sin(rad) * size * 0.75)
            pc = center_c + int(np.cos(rad) * size * 0.75)
            for dr in range(-size, size + 1):
                for dc in range(-size, size + 1):
                    if dr*dr + dc*dc <= (size*0.7)**2:
                        rr, cc = pr + dr, pc + dc
                        if 0 <= rr < 64 and 0 <= cc < 64:
                            dist = np.sqrt(dr*dr + dc*dc)
                            grid[rr, cc] = C['ROSE_P'] if dist <= size*0.3 else (C['ROSE_M'] if dist <= size*0.5 else C['ROSE_D'])
        for dr in range(-3, 4):
            for dc in range(-3, 4):
                if dr*dr + dc*dc <= 9: grid[center_r + dr, center_c + dc] = C['STAMEN']
        for angle_deg in range(0, 360, 45):
            rad = np.radians(angle_deg)
            sr = center_r + int(np.sin(rad) * 3)
            sc = center_c + int(np.cos(rad) * 3)
            if 0 <= sr < 64 and 0 <= sc < 64: grid[sr, sc] = C['POLLEN']
        grid[center_r, center_c] = C['WHT']

    draw_sakura(22, 18, 9)
    draw_sakura(34, 38, 11)
    draw_sakura(48, 22, 8)

    for br, bc in [(14, 38), (42, 54)]:
        for dr in range(-2, 3):
            for dc in range(-2, 3):
                if dr*dr + dc*dc <= 4: grid[br+dr, bc+dc] = C['BUD_BL']
        grid[br-1, bc] = C['LEAF_L']
        grid[br, bc-1] = C['LEAF_D']

    for fr, fc in [(10, 48), (18, 56), (30, 58), (56, 42), (58, 12), (52, 5)]:
        for dr, dc in [(0,0), (0,1), (1,0), (1,1), (-1,0)]: grid[fr+dr, fc+dc] = C['ROSE_M']
        grid[fr, fc] = C['WHT']

    apply_outline(grid, C['OUT'])
    return grid

# 2. SUNFLOWERS (prod_flowers_0002)
def draw_sunflowers() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':    hex_to_rgba("#1F1300"),
        'PETAL_L':hex_to_rgba("#FEF08A"),
        'PETAL_M':hex_to_rgba("#FACC15"),
        'PETAL_D':hex_to_rgba("#EAB308"),
        'PETAL_O':hex_to_rgba("#F97316"),
        'DISK_L': hex_to_rgba("#854D0E"),
        'DISK_M': hex_to_rgba("#713F12"),
        'DISK_D': hex_to_rgba("#451A03"),
        'STEM_L': hex_to_rgba("#4ADE80"),
        'STEM_M': hex_to_rgba("#16A34A"),
        'STEM_D': hex_to_rgba("#14532D"),
        'LEAF_L': hex_to_rgba("#22C55E"),
        'LEAF_D': hex_to_rgba("#15803D")
    }
    # Flower head centered at (28, 32), seed disk radius 11
    # Stem going down (r=36..64, c=30..34)
    draw_rect(grid, 36, 30, 63, 34, C['STEM_M'])
    grid[36:64, 34] = C['STEM_D']
    grid[36:64, 30] = C['STEM_L']

    # Big green leaves on stem
    draw_ellipse(grid, 48, 20, 8, 12, C['LEAF_L'])
    draw_ellipse(grid, 50, 22, 6, 9, C['LEAF_D'])
    draw_ellipse(grid, 44, 44, 7, 11, C['LEAF_L'])
    draw_ellipse(grid, 46, 42, 5, 8, C['LEAF_D'])

    # Radiating golden petals (two layers)
    cr, cc = 28, 32
    for deg in range(0, 360, 15):
        rad = np.radians(deg)
        # Outer petal tip
        pr = cr + int(np.sin(rad) * 23)
        pc = cc + int(np.cos(rad) * 23)
        # Inner mid
        mr = cr + int(np.sin(rad) * 16)
        mc = cc + int(np.cos(rad) * 16)
        for dr in range(-3, 4):
            for dc in range(-3, 4):
                if dr*dr + dc*dc <= 7:
                    if 0 <= pr+dr < 64 and 0 <= pc+dc < 64:
                        grid[pr+dr, pc+dc] = C['PETAL_L']
                    if 0 <= mr+dr < 64 and 0 <= mc+dc < 64:
                        grid[mr+dr, mc+dc] = C['PETAL_M']

    # Seed disk (r=17..39, c=21..43)
    draw_ellipse(grid, cr, cc, 11, 11, C['DISK_D'])
    draw_ellipse(grid, cr, cc, 9, 9, C['DISK_M'])
    # Seed texture dots
    for r in range(cr - 8, cr + 9):
        for c in range(cc - 8, cc + 9):
            if (r - cr)**2 + (c - cc)**2 <= 64:
                if (r + c) % 3 == 0: grid[r, c] = C['DISK_L']

    apply_outline(grid, C['OUT'])
    return grid

# 3. RED ROSE (prod_flowers_0003)
def draw_red_rose() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':    hex_to_rgba("#1F0407"),
        'ROSE_W': hex_to_rgba("#FECDD3"),
        'ROSE_L': hex_to_rgba("#FB7185"),
        'ROSE_BR':hex_to_rgba("#F43F5E"),
        'ROSE_M': hex_to_rgba("#E11D48"),
        'ROSE_D': hex_to_rgba("#BE123C"),
        'ROSE_DK':hex_to_rgba("#881337"),
        'ROSE_DP':hex_to_rgba("#4C0519"),
        'STEM_L': hex_to_rgba("#4ADE80"),
        'STEM_M': hex_to_rgba("#16A34A"),
        'STEM_D': hex_to_rgba("#14532D"),
        'DEW':    hex_to_rgba("#FFFFFF"),
        'LEAF':   hex_to_rgba("#15803D")
    }
    # Stem (r=38..64, c=30..34)
    draw_rect(grid, 38, 30, 63, 34, C['STEM_M'])
    grid[38:64, 34] = C['STEM_D']
    grid[38:64, 30] = C['STEM_L']
    # Thorns & Leaves
    grid[50, 27:30] = C['STEM_D']
    draw_ellipse(grid, 46, 20, 5, 8, C['LEAF'])
    draw_ellipse(grid, 54, 42, 5, 8, C['LEAF'])

    # Rose Bloom concentric spiral petals (centered at 26, 32)
    cr, cc = 26, 32
    # Outer cup
    draw_ellipse(grid, cr + 4, cc, 16, 20, C['ROSE_DK'])
    draw_ellipse(grid, cr, cc, 14, 18, C['ROSE_M'])
    draw_ellipse(grid, cr - 2, cc, 11, 14, C['ROSE_BR'])
    draw_ellipse(grid, cr - 4, cc, 8, 10, C['ROSE_L'])
    # Petal folds (spiral curves)
    for deg in range(0, 720, 10):
        rad = np.radians(deg)
        dist = deg * 0.02
        pr = int(cr - 4 + np.sin(rad) * dist)
        pc = int(cc + np.cos(rad) * dist)
        if 0 <= pr < 64 and 0 <= pc < 64:
            grid[pr, pc] = C['ROSE_DP']
            if 0 <= pr-1 < 64: grid[pr-1, pc] = C['ROSE_W']

    # Glistening Dew drop
    grid[22, 26] = C['DEW']
    grid[23, 26] = C['DEW']

    apply_outline(grid, C['OUT'])
    return grid

# 4. PURPLE LAVENDER (prod_flowers_0004)
def draw_purple_lavender() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':    hex_to_rgba("#1E1428"),
        'JUG_W':  hex_to_rgba("#F8FAFC"),
        'JUG_S':  hex_to_rgba("#CBD5E1"),
        'JUG_DK': hex_to_rgba("#94A3B8"),
        'LAV_W':  hex_to_rgba("#F3E8FF"),
        'LAV_L':  hex_to_rgba("#D8B4FE"),
        'LAV_M':  hex_to_rgba("#A855F7"),
        'LAV_D':  hex_to_rgba("#7E22CE"),
        'LAV_DK': hex_to_rgba("#581C87"),
        'SAGE_L': hex_to_rgba("#86EFAC"),
        'SAGE_M': hex_to_rgba("#22C55E"),
        'SAGE_D': hex_to_rgba("#15803D"),
        'RIBBON': hex_to_rgba("#C084FC")
    }
    # White ceramic French pitcher with handle on right (c=44..54) and spout on left (c=16..22)
    # Pitcher body (r=36..60, c=20..44)
    for r in range(36, 61):
        t = (r - 36) / 24.0
        hw = int(8 + t * 4) if r <= 52 else int(12 - (r - 52) * 1.5)
        for c in range(32 - hw, 32 + hw + 1):
            grid[r, c] = C['JUG_W'] if c <= 32 else C['JUG_S']
            if c >= 32 + hw - 1: grid[r, c] = C['JUG_DK']

    # Pitcher Spout on left (r=32..38, c=16..24)
    for r in range(32, 38):
        grid[r, 18:24] = C['JUG_W']

    # Pitcher curved Handle on right (r=36..54, c=42..54)
    for deg in range(-70, 70, 10):
        rad = np.radians(deg)
        hr = int(45 + np.sin(rad) * 9)
        hc = int(44 + np.cos(rad) * 9)
        draw_rect(grid, hr, hc, hr + 1, hc + 1, C['JUG_W'])

    # Pitcher neck & rim (r=32..36, c=22..40)
    draw_ellipse(grid, 34, 30, 2, 8, C['JUG_S'])

    # Lilac Ribbon tied around pitcher neck with dangling tails
    draw_rect(grid, 37, 22, 39, 40, C['RIBBON'])
    grid[40:48, 28] = C['RIBBON']
    grid[40:46, 30] = C['RIBBON']

    # Spikes of Lavender flowers bursting out (r=8..32)
    spikes = [
        (8, 28, 22), (6, 34, 24), (10, 22, 18), (12, 40, 18), (16, 16, 14), (14, 46, 14)
    ]
    for top_r, sc, length in spikes:
        # Green stem down to pitcher mouth
        for r in range(top_r + length - 6, 34):
            grid[r, sc] = C['SAGE_M']
        # Flower florets along spike
        for r in range(top_r, top_r + length):
            if r % 2 == 0:
                grid[r, sc - 1] = C['LAV_L']
                grid[r, sc] = C['LAV_M']
                grid[r, sc + 1] = C['LAV_D']
            else:
                grid[r, sc - 1] = C['LAV_M']
                grid[r, sc] = C['LAV_W']
                grid[r, sc + 1] = C['LAV_DK']

    # Sage leaves poking out from neck
    for r in range(28, 36):
        grid[r, 20] = C['SAGE_L']
        grid[r, 42] = C['SAGE_L']

    apply_outline(grid, C['OUT'])
    return grid

# 5. WATER LILY (prod_flowers_0005)
def draw_water_lily() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':    hex_to_rgba("#062024"),
        'WATER_D':hex_to_rgba("#083344"),
        'WATER_M':hex_to_rgba("#0E7490"),
        'WATER_L':hex_to_rgba("#22D3EE"),
        'PAD_L':  hex_to_rgba("#4ADE80"),
        'PAD_M':  hex_to_rgba("#16A34A"),
        'PAD_D':  hex_to_rgba("#14532D"),
        'PETAL_W':hex_to_rgba("#FFFFFF"),
        'PETAL_P':hex_to_rgba("#FCE7F3"),
        'PETAL_M':hex_to_rgba("#F472B6"),
        'PETAL_D':hex_to_rgba("#DB2777"),
        'GOLD_L': hex_to_rgba("#FEF08A"),
        'GOLD_D': hex_to_rgba("#CA8A04"),
        'RIPPLE': hex_to_rgba("#67E8F9")
    }
    # Dark Pond Water backdrop (r=24..64, c=0..64)
    for r in range(20, 64):
        grid[r, :] = C['WATER_D']
        if r % 4 == 0:
            for c in range(64):
                if (r + c) % 6 == 0: grid[r, c] = C['WATER_M']

    # Large Round Lily Pad with triangular notch (centered at r=40, c=32, rad_r=14, rad_c=26)
    cr, cc = 40, 32
    for r in range(cr - 14, cr + 15):
        for c in range(cc - 26, cc + 27):
            if ((r - cr)/14.0)**2 + ((c - cc)/26.0)**2 <= 1.0:
                # Triangular notch at bottom right
                if not (r >= cr and c >= cc and (r - cr) * 1.5 >= (c - cc)):
                    grid[r, c] = C['PAD_L'] if r < cr else C['PAD_M']
                    if abs(c - cc) > 22 or abs(r - cr) > 11: grid[r, c] = C['PAD_D']

    # Water Ripples around lily pad
    draw_ellipse(grid, cr, cc, 16, 30, C['RIPPLE'])

    # Lotus Flower blooming at center (cr=34, cc=32)
    # Layered pointed petals
    for deg in range(0, 180, 20):
        rad = np.radians(deg)
        pr = int(34 - np.sin(rad) * 14)
        pc = int(32 + np.cos(rad) * 16)
        draw_ellipse(grid, pr, pc, 6, 4, C['PETAL_M'])
        draw_ellipse(grid, pr, pc, 4, 3, C['PETAL_P'])

    # Inner white petals
    draw_ellipse(grid, 32, 32, 8, 10, C['PETAL_W'])
    grid[30:35, 30:35] = C['PETAL_W']

    # Golden pollen center
    draw_ellipse(grid, 33, 32, 4, 5, C['GOLD_L'])
    grid[33, 32] = C['GOLD_D']

    apply_outline(grid, C['OUT'])
    return grid

# 6. YELLOW DAFFODIL (prod_flowers_0006)
def draw_yellow_daffodil() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C1917"),
        'PETAL_L':  hex_to_rgba("#FEF08A"),
        'PETAL_M':  hex_to_rgba("#FACC15"),
        'TRUMP_M':  hex_to_rgba("#EAB308"),
        'TRUMP_D':  hex_to_rgba("#CA8A04"),
        'TRUMP_OR': hex_to_rgba("#F97316"),
        'STEM_L':   hex_to_rgba("#86EFAC"),
        'STEM_M':   hex_to_rgba("#22C55E"),
        'STEM_D':   hex_to_rgba("#15803D"),
        'DEW':      hex_to_rgba("#FFFFFF")
    }
    # Slender Green Stem curving from (28, 30) down to (60, 40)
    for r in range(28, 62):
        c_st = int(30 + (r - 28) * 0.3)
        draw_rect(grid, r, c_st - 1, r, c_st + 2, C['STEM_M'])
        grid[r, c_st - 1] = C['STEM_L']
        grid[r, c_st + 2] = C['STEM_D']

    # Blade-like green daffodil leaves (c=16..26 and c=44..54)
    for r in range(32, 60):
        grid[r, int(22 - (r - 32) * 0.2)] = C['STEM_L']
        grid[r, int(23 - (r - 32) * 0.2)] = C['STEM_M']
        grid[r, int(46 + (r - 32) * 0.15)] = C['STEM_M']
        grid[r, int(47 + (r - 32) * 0.15)] = C['STEM_D']

    # 6 Star-shaped Outer Petals radiating from center (cr=24, cc=28)
    cr, cc = 24, 28
    for deg in range(0, 360, 60):
        rad = np.radians(deg)
        pr = int(cr + np.sin(rad) * 14)
        pc = int(cc + np.cos(rad) * 16)
        draw_ellipse(grid, pr, pc, 6, 7, C['PETAL_M'])
        draw_ellipse(grid, pr, pc, 4, 5, C['PETAL_L'])

    # Trumpet / Corona Flute in center (facing forward-left: r=18..30, c=20..36)
    draw_ellipse(grid, 24, 28, 7, 9, C['TRUMP_M'])
    draw_ellipse(grid, 24, 26, 5, 7, C['TRUMP_D'])
    # Ruffled trumpet rim with orange frills
    for deg in range(0, 360, 30):
        rad = np.radians(deg)
        rr = int(24 + np.sin(rad) * 6)
        rc = int(26 + np.cos(rad) * 8)
        grid[rr, rc] = C['TRUMP_OR']

    # Dew drop on top petal
    grid[12, 28] = C['DEW']

    apply_outline(grid, C['OUT'])
    return grid

# 7. BLUE HYDRANGEA (prod_flowers_0007)
def draw_blue_hydrangea() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'BASKET_L': hex_to_rgba("#D97706"),
        'BASKET_D': hex_to_rgba("#78350F"),
        'LEAF_L':   hex_to_rgba("#4ADE80"),
        'LEAF_M':   hex_to_rgba("#16A34A"),
        'LEAF_D':   hex_to_rgba("#14532D"),
        'HYD_W':    hex_to_rgba("#E0F2FE"),
        'HYD_L':    hex_to_rgba("#93C5FD"),
        'HYD_M':    hex_to_rgba("#3B82F6"),
        'HYD_D':    hex_to_rgba("#1D4ED8"),
        'HYD_PR':   hex_to_rgba("#A855F7"),
        'PISTIL':   hex_to_rgba("#FEF08A")
    }
    # Rustic Woven Wicker Basket at bottom (r=44..62, c=18..46)
    for r in range(44, 62):
        t = (r - 44) / 18.0
        hw = int(14 - t * 3)
        for c in range(32 - hw, 32 + hw + 1):
            grid[r, c] = C['BASKET_L'] if (r + c) % 4 < 2 else C['BASKET_D']

    # Large Green Serrated Leaves behind bloom (r=28..46, c=8..56)
    draw_ellipse(grid, 38, 16, 7, 10, C['LEAF_M'])
    grid[36:42, 12:20] = C['LEAF_L']
    draw_ellipse(grid, 38, 48, 7, 10, C['LEAF_M'])
    grid[36:42, 44:52] = C['LEAF_D']

    # Massive Hydrangea Dome Cluster (centered r=24, c=32, rad=17)
    draw_ellipse(grid, 24, 32, 17, 19, C['HYD_D'])

    # Multitude of 4-Petal Florets across dome
    floret_centers = [
        (14, 32), (18, 24), (18, 40), (22, 18), (22, 32), (22, 46),
        (26, 26), (26, 38), (30, 20), (30, 32), (30, 44), (12, 26), (12, 38)
    ]
    for fr, fc in floret_centers:
        for dr, dc in [(-2,0), (2,0), (0,-2), (0,2)]:
            draw_ellipse(grid, fr + dr, fc + dc, 2, 2, C['HYD_M'])
            grid[fr + dr, fc + dc] = C['HYD_L']
        grid[fr, fc] = C['PISTIL']
        # Tint with lilac/periwinkle
        if (fr + fc) % 3 == 0:
            grid[fr - 1, fc - 1] = C['HYD_PR']

    # Highlights on upper petals
    for r in range(10, 20):
        for c in range(24, 40):
            if grid[r, c, 0] == C['HYD_L'][0] and (r + c) % 2 == 0:
                grid[r, c] = C['HYD_W']

    apply_outline(grid, C['OUT'])
    return grid

# 8. CALLA LILY (prod_flowers_0008)
def draw_calla_lily() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'LILY_W':   hex_to_rgba("#FFFFFF"),
        'LILY_CRM': hex_to_rgba("#F8FAFC"),
        'LILY_SHD': hex_to_rgba("#CBD5E1"),
        'SPADIX_Y': hex_to_rgba("#FACC15"),
        'SPADIX_O': hex_to_rgba("#EAB308"),
        'STEM_L':   hex_to_rgba("#86EFAC"),
        'STEM_M':   hex_to_rgba("#22C55E"),
        'STEM_D':   hex_to_rgba("#15803D"),
        'LEAF_L':   hex_to_rgba("#4ADE80"),
        'LEAF_D':   hex_to_rgba("#166534")
    }
    # Slender graceful curving stem from (32, 28) down to (62, 22)
    for r in range(32, 63):
        c_st = int(28 - (r - 32) * 0.2)
        draw_rect(grid, r, c_st - 1, r, c_st + 2, C['STEM_M'])
        grid[r, c_st - 1] = C['STEM_L']
        grid[r, c_st + 2] = C['STEM_D']

    # Broad Arrow-shaped Calla Leaf on right (r=36..60, c=34..54)
    for r in range(36, 61):
        hw = int((r - 36) * 0.4) if r <= 48 else int((60 - r) * 0.7)
        draw_rect(grid, r, 42 - hw, r, 42 + hw, C['LEAF_D'])
        grid[r, 42 - hw:42] = C['LEAF_L']
        # White leaf speckles
        if (r + 42) % 5 == 0:
            grid[r, 42] = C['LILY_CRM']

    # Sculpted Elegant White Spathe Horn (r=8..36, c=16..44)
    # Flaring trumpet cone
    for r in range(12, 34):
        t = (r - 12) / 22.0
        hw = int(12 - t * 8)
        draw_rect(grid, r, 30 - hw, r, 30 + hw, C['LILY_CRM'])
        grid[r, 30:30 + hw + 1] = C['LILY_SHD']
        grid[r, 30 - hw:30] = C['LILY_W']

    # Curled Spathe Lip curving back (r=6..14, c=24..42)
    draw_ellipse(grid, 10, 32, 5, 8, C['LILY_W'])
    draw_ellipse(grid, 12, 34, 3, 5, C['LILY_SHD'])

    # Golden Yellow Spadix Spike pointing up-right (r=14..26, c=29..35)
    for i in range(12):
        sr = 26 - i
        sc = 30 + int(i * 0.3)
        draw_rect(grid, sr, sc, sr, sc + 2, C['SPADIX_Y'])
        grid[sr, sc + 2] = C['SPADIX_O']

    apply_outline(grid, C['OUT'])
    return grid

# 9. ORANGE MARIGOLD (prod_flowers_0009)
def draw_orange_marigold() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'PETAL_R':  hex_to_rgba("#DC2626"),
        'PETAL_OR': hex_to_rgba("#EA580C"),
        'PETAL_BR': hex_to_rgba("#F97316"),
        'PETAL_Y':  hex_to_rgba("#FACC15"),
        'PETAL_GL': hex_to_rgba("#FEF08A"),
        'STEM_M':   hex_to_rgba("#16A34A"),
        'STEM_D':   hex_to_rgba("#14532D"),
        'POT_M':    hex_to_rgba("#C2410C"),
        'POT_D':    hex_to_rgba("#7C2D12")
    }
    # Terracotta saucer at bottom (r=54..62, c=12..52)
    draw_ellipse(grid, 58, 32, 4, 18, C['POT_M'])
    grid[58:62, 14:50] = C['POT_D']

    # Central Sturdy Stem (r=38..56, c=31..33)
    draw_rect(grid, 38, 31, 56, 33, C['STEM_M'])
    grid[38:57, 33] = C['STEM_D']

    # Feathery pinnate foliage leaves flanking stem (r=36..52, c=14..50)
    for r in range(40, 52, 3):
        grid[r, 22:30] = C['STEM_M']
        grid[r - 1, 24:28] = C['STEM_D']
        grid[r, 34:42] = C['STEM_M']
        grid[r - 1, 36:40] = C['STEM_D']

    # Full Round Pom-Pom Blossom (center r=24, c=32, rad=16)
    # Concentric ruffled layers from dark crimson base to golden center
    draw_ellipse(grid, 24, 32, 16, 17, C['PETAL_R'])

    # Tier 2: Fiery Orange ruffled petals
    for deg in range(0, 360, 20):
        rad = np.radians(deg)
        pr = int(24 + np.sin(rad) * 12)
        pc = int(32 + np.cos(rad) * 13)
        draw_ellipse(grid, pr, pc, 4, 4, C['PETAL_OR'])
        grid[pr, pc] = C['PETAL_BR']

    # Tier 3: Bright Tangerine/Yellow inner ruffles
    for deg in range(10, 370, 30):
        rad = np.radians(deg)
        pr = int(24 + np.sin(rad) * 7)
        pc = int(32 + np.cos(rad) * 8)
        draw_ellipse(grid, pr, pc, 3, 3, C['PETAL_Y'])

    # Tier 4: Golden crown center (rad=4)
    draw_ellipse(grid, 24, 32, 4, 4, C['PETAL_GL'])
    grid[24, 32] = C['PETAL_OR']

    apply_outline(grid, C['OUT'])
    return grid

# 10. TROPICAL HIBISCUS (prod_flowers_0010)
def draw_tropical_hibiscus() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1F0410"),
        'LEAF_L':   hex_to_rgba("#4ADE80"),
        'LEAF_M':   hex_to_rgba("#16A34A"),
        'LEAF_D':   hex_to_rgba("#14532D"),
        'RED_DEP':  hex_to_rgba("#881337"),
        'RED_M':    hex_to_rgba("#E11D48"),
        'PINK_L':   hex_to_rgba("#FB7185"),
        'PINK_W':   hex_to_rgba("#FFE4E6"),
        'STAMEN_R': hex_to_rgba("#BE123C"),
        'ANTHER_Y': hex_to_rgba("#FDE047")
    }
    # Large Dark Tropical Leaves in background (r=8..56, c=4..60)
    draw_ellipse(grid, 20, 16, 12, 10, C['LEAF_M'])
    grid[16:24, 12:20] = C['LEAF_L']
    draw_ellipse(grid, 44, 48, 12, 10, C['LEAF_M'])
    grid[42:50, 44:52] = C['LEAF_D']
    draw_ellipse(grid, 48, 16, 10, 10, C['LEAF_D'])

    # 5 Broad Overlapping Hibiscus Petals (center r=32, c=32)
    petal_angles = [0, 72, 144, 216, 288]
    for deg in petal_angles:
        rad = np.radians(deg)
        pr = int(32 + np.sin(rad) * 13)
        pc = int(32 + np.cos(rad) * 14)
        draw_ellipse(grid, pr, pc, 8, 9, C['RED_M'])
        draw_ellipse(grid, pr, pc, 5, 6, C['PINK_L'])
        # Edge highlights
        grid[pr, pc] = C['PINK_W']

    # Deep Crimson/Burgundy Throat Center (rad 6)
    draw_ellipse(grid, 32, 32, 6, 6, C['RED_DEP'])

    # Long Curving Stamen Column extending top-right (from (32, 32) to (12, 46))
    for i in range(22):
        sr = int(32 - i * 0.9)
        sc = int(32 + i * 0.7)
        draw_rect(grid, sr, sc, sr, sc + 1, C['STAMEN_R'])

    # Golden Anthers / Pollen Grains bursting at stamen tip (r=8..16, c=42..52)
    anthers = [(10, 46), (12, 48), (8, 48), (12, 44), (14, 50), (10, 52)]
    for ar, ac in anthers:
        draw_ellipse(grid, ar, ac, 2, 2, C['ANTHER_Y'])

    apply_outline(grid, C['OUT'])
    return grid

FLOWERS_ARTWORKS = [
    ("prod_flowers_0001", "Cherry Blossom",   "flowers", draw_cherry_blossom),
    ("prod_flowers_0002", "Sunflowers",       "flowers", draw_sunflowers),
    ("prod_flowers_0003", "Red Rose",         "flowers", draw_red_rose),
    ("prod_flowers_0004", "Purple Lavender",  "flowers", draw_purple_lavender),
    ("prod_flowers_0005", "Water Lily",       "flowers", draw_water_lily),
    ("prod_flowers_0006", "Yellow Daffodil",  "flowers", draw_yellow_daffodil),
    ("prod_flowers_0007", "Blue Hydrangea",   "flowers", draw_blue_hydrangea),
    ("prod_flowers_0008", "Calla Lily",       "flowers", draw_calla_lily),
    ("prod_flowers_0009", "Orange Marigold",  "flowers", draw_orange_marigold),
    ("prod_flowers_0010", "Tropical Hibiscus","flowers", draw_tropical_hibiscus),
]
