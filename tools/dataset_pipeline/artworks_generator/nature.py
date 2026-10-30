"""
Nature category artwork generators (prod_nature_0001 to prod_nature_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect


# 1. FUJI SUNSET (prod_nature_0001)
def draw_fuji_sunset() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'SKY_NAVY': hex_to_rgba("#1C153B"),
        'SKY_VIO':  hex_to_rgba("#3C1E55"),
        'SKY_MAG':  hex_to_rgba("#6F235E"),
        'SKY_ROSE': hex_to_rgba("#AB325A"),
        'SKY_COR':  hex_to_rgba("#DB4B46"),
        'SKY_ORG':  hex_to_rgba("#F17B32"),
        'SKY_AMB':  hex_to_rgba("#FFAC38"),
        'SKY_GLD':  hex_to_rgba("#FFE26E"),
        'SUN_CORE': hex_to_rgba("#FFF5C0"),
        'SUN_GLOW': hex_to_rgba("#FF7043"),
        'SNOW_W':   hex_to_rgba("#FFFFFF"),
        'SNOW_S':   hex_to_rgba("#B9CEE6"),
        'MTN_UPP':  hex_to_rgba("#5F527E"),
        'MTN_MID':  hex_to_rgba("#3A3258"),
        'MTN_BASE': hex_to_rgba("#221D38"),
        'TREES':    hex_to_rgba("#0C091A")
    }
    for r in range(64):
        for c in range(64):
            if r < 8:    grid[r, c] = C['SKY_NAVY']
            elif r < 14: grid[r, c] = C['SKY_VIO']
            elif r < 20: grid[r, c] = C['SKY_MAG']
            elif r < 26: grid[r, c] = C['SKY_ROSE']
            elif r < 32: grid[r, c] = C['SKY_COR']
            elif r < 38: grid[r, c] = C['SKY_ORG']
            elif r < 44: grid[r, c] = C['SKY_AMB']
            else:        grid[r, c] = C['SKY_GLD']

    for r in range(64):
        for c in range(64):
            dist2 = (r - 34)**2 + (c - 32)**2
            if dist2 <= 169:
                grid[r, c] = C['SUN_CORE'] if dist2 <= 64 else C['SUN_GLOW']

    for r in range(24, 58):
        hw = 7 + int((r - 24) * 0.65)
        for c in range(32 - hw, 32 + hw + 1):
            if c < 0 or c >= 64: continue
            is_snow = False
            if r <= 29: is_snow = True
            elif r <= 35:
                finger_offset = (c % 4 == 0 or c % 5 == 0) and r <= 33
                deep_crevice = (c in [28, 32, 36]) and r <= 35
                is_snow = finger_offset or deep_crevice

            if is_snow: grid[r, c] = C['SNOW_W'] if c <= 32 else C['SNOW_S']
            else:
                if r < 38:   grid[r, c] = C['MTN_UPP']
                elif r < 48: grid[r, c] = C['MTN_MID']
                else:        grid[r, c] = C['MTN_BASE']

    for r in range(56, 64):
        for c in range(64):
            if r < 59: grid[r, c] = C['SKY_MAG'] if (r + c) % 2 == 0 else C['SKY_ORG']
            else: grid[r, c] = C['TREES']

    for c in range(0, 16):
        h = 18 - c
        for r in range(64 - h, 64): grid[r, c] = C['TREES']
    for c in range(48, 64):
        h = 2 + (c - 48)
        for r in range(64 - h, 64): grid[r, c] = C['TREES']

    for r in range(46, 54):
        w = (r - 46) * 2
        for c in range(14 - w//2, 14 + w//2 + 1):
            if 0 <= c < 64: grid[r, c] = C['TREES']

    return grid

# 2. NORTHERN LIGHTS (prod_nature_0002)
def draw_northern_lights() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'SKY_DEEP': hex_to_rgba("#050814"),
        'SKY_MID':  hex_to_rgba("#0C152B"),
        'AURORA_P': hex_to_rgba("#C084FC"),
        'AURORA_M': hex_to_rgba("#4ADE80"),
        'AURORA_L': hex_to_rgba("#86EFAC"),
        'AURORA_C': hex_to_rgba("#22D3EE"),
        'STAR':     hex_to_rgba("#FFFFFF"),
        'MTN_DK':   hex_to_rgba("#1E293B"),
        'SNOW_PK':  hex_to_rgba("#E2E8F0"),
        'SNOW_SH':  hex_to_rgba("#94A3B8"),
        'ICE_LAKE': hex_to_rgba("#0F172A"),
        'ICE_REFL': hex_to_rgba("#14532D"),
        'TREES':    hex_to_rgba("#022c22"),
        'TREE_SNOW':hex_to_rgba("#F8FAFC"),
        'SHADOW':   hex_to_rgba("#020617")
    }
    # Night sky base
    grid[:, :] = C['SKY_DEEP']
    for r in range(20, 40):
        grid[r, :] = C['SKY_MID']

    # Starlight dots
    for r, c in [(4, 12), (7, 28), (5, 48), (12, 58), (18, 6), (9, 38), (15, 22)]:
        grid[r, c] = C['STAR']

    # Aurora wave ribbon sweeping diagonally
    for c in range(64):
        wave_r = int(16 + np.sin(c * 0.12) * 6 + np.cos(c * 0.05) * 4)
        for dr in range(-8, 8):
            r = wave_r + dr
            if 0 <= r < 64:
                if dr < -4: grid[r, c] = C['AURORA_P']
                elif dr < -1: grid[r, c] = C['AURORA_C']
                elif dr < 4: grid[r, c] = C['AURORA_L']
                else: grid[r, c] = C['AURORA_M']

    # Snowy Jagged Mountain peaks (r=32..50)
    for c in range(64):
        # Two peaks at c=18 and c=44
        h1 = max(0, 16 - abs(c - 18))
        h2 = max(0, 14 - abs(c - 44))
        peak_h = max(h1, h2)
        top_r = 44 - peak_h
        for r in range(top_r, 52):
            if r <= top_r + 4:
                grid[r, c] = C['SNOW_PK'] if c % 2 == 0 else C['SNOW_SH']
            else:
                grid[r, c] = C['MTN_DK']

    # Frozen Lake in foreground (r=52..64)
    for r in range(52, 64):
        for c in range(64):
            grid[r, c] = C['ICE_REFL'] if (r + c) % 3 == 0 else C['ICE_LAKE']

    # Silhouette Pine forest on lake shores
    for c in range(0, 24):
        th = (24 - c) // 2
        for r in range(64 - th, 64): grid[r, c] = C['TREES']
    for c in range(46, 64):
        th = (c - 46) // 2
        for r in range(64 - th, 64): grid[r, c] = C['TREES']

    return grid

# 3. TROPICAL WATERFALL (prod_nature_0003)
def draw_tropical_waterfall() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'ROCK_D':   hex_to_rgba("#1F2937"),
        'ROCK_M':   hex_to_rgba("#374151"),
        'ROCK_L':   hex_to_rgba("#4B5563"),
        'MOSS':     hex_to_rgba("#15803D"),
        'LEAF_L':   hex_to_rgba("#4ADE80"),
        'LEAF_D':   hex_to_rgba("#166534"),
        'WATER_W':  hex_to_rgba("#FFFFFF"),
        'WATER_CY': hex_to_rgba("#67E8F9"),
        'WATER_BL': hex_to_rgba("#06B6D4"),
        'POOL_CY':  hex_to_rgba("#0891B2"),
        'POOL_DK':  hex_to_rgba("#0E7490"),
        'POOL_DEP': hex_to_rgba("#164E63"),
        'FOAM':     hex_to_rgba("#E0F2FE"),
        'FLOWER':   hex_to_rgba("#FB7185")
    }
    # Volcanic Rock Cliff backdrop
    grid[:, :] = C['ROCK_M']
    for r in range(64):
        for c in range(64):
            if (r + c) % 4 == 0: grid[r, c] = C['ROCK_L']
            elif (r * 2 + c) % 5 == 0: grid[r, c] = C['ROCK_D']

    # Lush vegetation over cliff flanks
    for r in range(36):
        for c in range(16):
            if (16 - c) > r * 0.3: grid[r, c] = C['LEAF_D']
        for c in range(48, 64):
            if (c - 48) > r * 0.3: grid[r, c] = C['LEAF_D']
    # Tropical flowers in canopy
    for r, c in [(8, 8), (14, 6), (10, 56), (20, 58)]:
        grid[r, c] = C['FLOWER']

    # Cascading Waterfall (centered c=26..38, r=0..46)
    for r in range(46):
        # Slight winding flow
        cw = 28 + int(np.sin(r * 0.15) * 2)
        for c in range(cw - 4, cw + 7):
            if c in [cw - 4, cw + 6]: grid[r, c] = C['ROCK_D']
            elif c in [cw - 3, cw + 5]: grid[r, c] = C['WATER_CY']
            elif (r + c) % 2 == 0: grid[r, c] = C['WATER_W']
            else: grid[r, c] = C['WATER_BL']

    # Lagoon Pool at base (r=44..64, c=0..64)
    for r in range(44, 64):
        for c in range(64):
            dr = r - 44
            if dr < 4:
                # Splash and foam zone
                grid[r, c] = C['FOAM'] if abs(c - 30) <= 14 else C['POOL_CY']
            elif dr < 12: grid[r, c] = C['POOL_DK']
            else: grid[r, c] = C['POOL_DEP']

    # Huge monstera leaf overlapping pool on bottom-left
    draw_ellipse(grid, 54, 8, 8, 10, C['LEAF_L'])
    draw_ellipse(grid, 56, 12, 6, 8, C['LEAF_D'])
    # River stones bottom right
    draw_ellipse(grid, 58, 52, 4, 6, C['ROCK_M'])
    draw_ellipse(grid, 60, 42, 3, 5, C['ROCK_D'])

    return grid

# 4. AUTUMN FOREST (prod_nature_0004)
def draw_autumn_forest() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'SKY_AMB':  hex_to_rgba("#FEF3C7"),
        'SKY_GLD':  hex_to_rgba("#FDE68A"),
        'MAPLE_R':  hex_to_rgba("#DC2626"),
        'MAPLE_O':  hex_to_rgba("#EA580C"),
        'MAPLE_Y':  hex_to_rgba("#FBBF24"),
        'MAPLE_D':  hex_to_rgba("#991B1B"),
        'TRUNK':    hex_to_rgba("#57534E"),
        'TRUNK_D':  hex_to_rgba("#292524"),
        'PATH_L':   hex_to_rgba("#D97706"),
        'PATH_D':   hex_to_rgba("#92400E"),
        'GRASS_A':  hex_to_rgba("#CA8A04"),
        'GRASS_D':  hex_to_rgba("#713F12"),
        'LEAF_FALL':hex_to_rgba("#F97316"),
        'MIST':     hex_to_rgba("#FFFBEB"),
        'SUNBEAM':  hex_to_rgba("#FEF9C3")
    }
    # Golden autumn atmosphere
    for r in range(64):
        grid[r, :] = C['SKY_AMB'] if r < 24 else C['GRASS_A']

    # Canopy arches of autumn maples (r=0..32)
    for r in range(32):
        for c in range(64):
            dist_c = abs(c - 32)
            if dist_c >= 8 or r < 14:
                # Dappled autumn foliage
                f = (r * 7 + c * 11) % 4
                if f == 0: grid[r, c] = C['MAPLE_R']
                elif f == 1: grid[r, c] = C['MAPLE_O']
                elif f == 2: grid[r, c] = C['MAPLE_Y']
                else: grid[r, c] = C['MAPLE_D']

    # Sunbeams filtering through trees
    for s in range(0, 64, 16):
        for step in range(24):
            sr = 8 + step
            sc = s + step // 2
            if 0 <= sc < 64 and grid[sr, sc, 0] == C['SKY_AMB'][0]:
                grid[sr, sc] = C['SUNBEAM']

    # Tree Trunks framing scene (c=10..14, c=48..52)
    draw_rect(grid, 18, 10, 56, 13, C['TRUNK'])
    grid[18:57, 13] = C['TRUNK_D']
    draw_rect(grid, 20, 50, 56, 53, C['TRUNK'])
    grid[20:57, 53] = C['TRUNK_D']

    # Winding path from center horizon (r=32, c=32) expanding to bottom (r=64, c=16..48)
    for r in range(32, 64):
        t = (r - 32) / 32.0
        hw = int(3 + t * 18)
        pc = int(32 + np.sin(r * 0.15) * 4)
        for c in range(pc - hw, pc + hw + 1):
            if 0 <= c < 64:
                grid[r, c] = C['PATH_L'] if (r + c) % 3 == 0 else C['PATH_D']

    # Fallen leaves scattered on path and grass
    for r, c in [(36, 28), (42, 38), (48, 24), (52, 44), (58, 30), (60, 48)]:
        grid[r, c] = C['MAPLE_R']
        grid[r, c+1] = C['MAPLE_Y']

    return grid

# 5. DESERT OASIS (prod_nature_0005)
def draw_desert_oasis() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'SKY_TOP':  hex_to_rgba("#311042"),
        'SKY_MID':  hex_to_rgba("#701A75"),
        'SKY_CORAL':hex_to_rgba("#BE185D"),
        'SKY_GOLD': hex_to_rgba("#F59E0B"),
        'SUN':      hex_to_rgba("#FDE68A"),
        'PYRAMID':  hex_to_rgba("#831843"),
        'DUNE_LGT': hex_to_rgba("#FBBF24"),
        'DUNE_MID': hex_to_rgba("#D97706"),
        'DUNE_SHD': hex_to_rgba("#92400E"),
        'WATER_L':  hex_to_rgba("#38BDF8"),
        'WATER_D':  hex_to_rgba("#0284C7"),
        'PALM_TRK': hex_to_rgba("#78350F"),
        'PALM_GRN': hex_to_rgba("#15803D"),
        'PALM_LGT': hex_to_rgba("#4ADE80")
    }
    # Sunset Sky gradient
    for r in range(34):
        if r < 8: grid[r, :] = C['SKY_TOP']
        elif r < 16: grid[r, :] = C['SKY_MID']
        elif r < 24: grid[r, :] = C['SKY_CORAL']
        else: grid[r, :] = C['SKY_GOLD']

    # Big Sunset Sun at (22, 22)
    draw_ellipse(grid, 22, 22, 8, 8, C['SUN'])

    # Distant Pyramids on horizon (c=38..56, r=22..32)
    for r in range(22, 33):
        w = (r - 22) * 2
        for c in range(46 - w//2, 46 + w//2 + 1):
            if 0 <= c < 64: grid[r, c] = C['PYRAMID']

    # Desert Dunes (sweeping sinusoidal curves)
    for c in range(64):
        # Dune 1
        d1 = int(32 + np.sin(c * 0.08) * 5)
        for r in range(d1, 64):
            grid[r, c] = C['DUNE_LGT'] if r <= d1 + 6 else C['DUNE_MID']
        # Dune 2 in foreground
        d2 = int(48 + np.cos(c * 0.06) * 6)
        for r in range(d2, 64):
            grid[r, c] = C['DUNE_MID'] if c < 36 else C['DUNE_SHD']

    # Crystalline Oasis Pool (centered r=50, c=26, ellipse 7x14)
    draw_ellipse(grid, 50, 26, 7, 14, C['WATER_D'])
    draw_ellipse(grid, 50, 26, 4, 10, C['WATER_L'])

    # Curved Palm Tree on shore of oasis (trunk c=14..18, curving from r=52 to r=26)
    for r in range(26, 52):
        t = (52 - r) / 26.0
        tc = int(14 + np.sin(t * 1.5) * 6)
        grid[r, tc] = C['PALM_TRK']
        grid[r, tc+1] = C['PALM_TRK']

    # Palm Fronds bursting from trunk apex (r=26, c=20)
    frond_offsets = [
        (-4, -8), (-6, -4), (-7, 2), (-5, 8), (-3, 10), (1, 8), (2, -6)
    ]
    for dr, dc in frond_offsets:
        for step in range(8):
            fr = int(26 + dr * (step / 8.0))
            fc = int(20 + dc * (step / 8.0))
            if 0 <= fr < 64 and 0 <= fc < 64:
                grid[fr, fc] = C['PALM_LGT'] if step < 4 else C['PALM_GRN']

    return grid

# 6. VOLCANO ISLAND (prod_nature_0006)
def draw_volcano_island() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'SKY_D':    hex_to_rgba("#1E1B4B"),
        'SKY_M':    hex_to_rgba("#312E81"),
        'SKY_OR':   hex_to_rgba("#C2410C"),
        'SEA_D':    hex_to_rgba("#0C4A6E"),
        'SEA_M':    hex_to_rgba("#0284C7"),
        'FOAM':     hex_to_rgba("#BAE6FD"),
        'ROCK_D':   hex_to_rgba("#1C1917"),
        'ROCK_M':   hex_to_rgba("#44403C"),
        'LAVA_BR':  hex_to_rgba("#FEF08A"),
        'LAVA_OR':  hex_to_rgba("#EA580C"),
        'LAVA_RED': hex_to_rgba("#DC2626"),
        'SMOKE_L':  hex_to_rgba("#94A3B8"),
        'SMOKE_D':  hex_to_rgba("#475569")
    }
    # Twilight Sky gradient (r=0..36)
    for r in range(36):
        if r < 12: grid[r, :] = C['SKY_D']
        elif r < 24: grid[r, :] = C['SKY_M']
        else: grid[r, :] = C['SKY_OR']

    # Billowing volcanic smoke cloud rising (r=2..22, c=18..46)
    draw_ellipse(grid, 12, 32, 8, 12, C['SMOKE_D'])
    draw_ellipse(grid, 8, 30, 6, 8, C['SMOKE_L'])
    draw_ellipse(grid, 10, 36, 5, 7, C['SMOKE_L'])
    # Fire sparks in smoke
    grid[14, 28] = C['LAVA_BR']
    grid[8, 34] = C['LAVA_OR']
    grid[16, 38] = C['LAVA_BR']

    # Ocean water at base (r=48..64)
    for r in range(48, 64):
        grid[r, :] = C['SEA_D'] if r > 54 else C['SEA_M']
    # White water surf around island (r=48..52, c=6..58)
    for c in range(8, 56, 3):
        grid[50, c] = C['FOAM']
        grid[51, c + 1] = C['FOAM']

    # Volcano Conical Mountain Peak (r=22..52, c=8..56)
    for r in range(22, 52):
        t = (r - 22) / 30.0
        hw = int(6 + t * 20)
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['ROCK_M'])
        # Shadow on right side
        grid[r, 32:32 + hw + 1] = C['ROCK_D']

    # Molten Caldera Crater at summit (r=20..26, c=26..38)
    draw_ellipse(grid, 22, 32, 3, 7, C['LAVA_RED'])
    grid[22, 28:36] = C['LAVA_OR']
    grid[21:23, 30:34] = C['LAVA_BR']

    # Winding Lava rivers flowing down slope (r=24..48)
    for r in range(24, 48):
        c_lava = int(30 - (r - 24) * 0.3 + np.sin(r * 0.4) * 3)
        grid[r, c_lava:c_lava + 2] = C['LAVA_RED']
        grid[r, c_lava] = C['LAVA_OR']
        if r < 36: grid[r, c_lava] = C['LAVA_BR']

    apply_outline(grid, C['OUT'])
    return grid

# 7. SNOWY ALPS (prod_nature_0007)
def draw_snowy_alps() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C192C"),
        'SKY_T':    hex_to_rgba("#38BDF8"),
        'SKY_B':    hex_to_rgba("#BAE6FD"),
        'CLOUD':    hex_to_rgba("#FFFFFF"),
        'SNOW_W':   hex_to_rgba("#FFFFFF"),
        'SNOW_SHD': hex_to_rgba("#93C5FD"),
        'ROCK_L':   hex_to_rgba("#64748B"),
        'ROCK_D':   hex_to_rgba("#334155"),
        'ROCK_DK':  hex_to_rgba("#1E293B"),
        'PINE_L':   hex_to_rgba("#15803D"),
        'PINE_D':   hex_to_rgba("#052E16"),
        'GRASS':    hex_to_rgba("#4ADE80")
    }
    # Clear Alpine Blue Sky (r=0..38)
    for r in range(38):
        t = r / 38.0
        grid[r, :] = C['SKY_T'] if t < 0.5 else C['SKY_B']

    # Soft Clouds behind peak
    draw_ellipse(grid, 18, 50, 6, 12, C['CLOUD'])
    draw_ellipse(grid, 16, 46, 5, 8, C['CLOUD'])

    # Giant Alpine Horn Peak (summit at r=8, c=24)
    # Slopes down to (52, 2) on left and (52, 54) on right
    for r in range(8, 52):
        c_left = int(24 - (r - 8) * 0.5)
        c_right = int(24 + (r - 8) * 0.7)
        c_ridge = int(24 + (r - 8) * 0.1)
        # Sunlit left face (pure snow and light granite)
        for c in range(max(0, c_left), c_ridge):
            grid[r, c] = C['SNOW_W'] if (c - c_left) % 3 != 0 else C['ROCK_L']
        # Shadowed right face (icy blue shadow and dark slate)
        for c in range(c_ridge, min(64, c_right)):
            grid[r, c] = C['SNOW_SHD'] if (c_right - c) % 3 != 0 else C['ROCK_D']

    # Alpine Meadow Foreground (r=48..64, c=0..64)
    draw_rect(grid, 52, 0, 63, 63, C['GRASS'])
    grid[56:64, 0:64] = C['PINE_D']

    # Pine Trees in foreground (cluster at right r=40..58, c=38..60)
    pines = [(42, 44), (40, 52), (44, 58), (46, 48), (48, 38)]
    for pr, pc in pines:
        for step in range(12):
            hw = int(step * 0.4)
            draw_rect(grid, pr + step, pc - hw, pr + step, pc + hw, C['PINE_L'])
            grid[pr + step, pc:pc + hw + 1] = C['PINE_D']

    apply_outline(grid, C['OUT'])
    return grid

# 8. CORAL REEF (prod_nature_0008)
def draw_coral_reef() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#082F49"),
        'WATER_T':  hex_to_rgba("#38BDF8"),
        'WATER_M':  hex_to_rgba("#0284C7"),
        'WATER_D':  hex_to_rgba("#0369A1"),
        'RAY_SUN':  hex_to_rgba("#7DD3FC"),
        'SAND_L':   hex_to_rgba("#FEF3C7"),
        'SAND_D':   hex_to_rgba("#D97706"),
        'CORAL_PK': hex_to_rgba("#F43F5E"),
        'CORAL_RO': hex_to_rgba("#FB7185"),
        'CORAL_PR': hex_to_rgba("#C084FC"),
        'CORAL_OR': hex_to_rgba("#F97316"),
        'FISH_YEL': hex_to_rgba("#FACC15"),
        'FISH_BLK': hex_to_rgba("#0F172A"),
        'STAR_RED': hex_to_rgba("#E11D48")
    }
    # Underwater gradient (r=0..50)
    for r in range(50):
        grid[r, :] = C['WATER_T'] if r < 16 else (C['WATER_M'] if r < 32 else C['WATER_D'])

    # Diagonal Sun Rays filtering down from top-left
    for r in range(0, 36):
        c1 = int(r * 1.2)
        if 0 <= c1 < 64: grid[r, c1:c1 + 2] = C['RAY_SUN']
        c2 = int(16 + r * 1.2)
        if 0 <= c2 < 64: grid[r, c2:c2 + 2] = C['RAY_SUN']

    # Sandy Ocean Floor with dunes (r=48..64)
    draw_ellipse(grid, 58, 32, 8, 34, C['SAND_L'])
    grid[56:64, 0:64] = C['SAND_D']
    grid[52:58, 6:58] = C['SAND_L']

    # Red Starfish resting on sand (r=54, c=46)
    draw_ellipse(grid, 56, 48, 3, 3, C['STAR_RED'])
    for dr, dc in [(-3,0), (3,0), (0,-3), (0,3)]:
        grid[56 + dr, 48 + dc] = C['STAR_RED']

    # Brain Coral mounds on left (r=36..52, c=6..26)
    draw_ellipse(grid, 44, 16, 8, 10, C['CORAL_PK'])
    draw_ellipse(grid, 42, 16, 6, 8, C['CORAL_RO'])
    # Texture grooves
    for r in range(38, 48, 2):
        grid[r, 12:20] = C['CORAL_PK']

    # Purple Sea Fan Coral in center (r=26..46, c=24..40)
    for deg in range(40, 140, 15):
        rad = np.radians(deg)
        for d in range(16):
            cr = int(46 - np.sin(rad) * d)
            cc = int(32 + np.cos(rad) * d)
            if 0 <= cr < 64 and 0 <= cc < 64:
                grid[cr, cc] = C['CORAL_PR']

    # Orange Tube Coral Sponges on right (r=34..50, c=42..54)
    for cr, cc, h in [(38, 44, 12), (36, 48, 14), (40, 52, 10)]:
        draw_rect(grid, cr, cc - 2, cr + h, cc + 2, C['CORAL_OR'])
        draw_ellipse(grid, cr, cc, 2, 2, C['WATER_D']) # tube opening

    # Striped Angelfish swimming (r=18..24, c=38..48)
    draw_ellipse(grid, 20, 42, 4, 6, C['FISH_YEL'])
    grid[18:23, 40] = C['FISH_BLK']
    grid[18:23, 44] = C['FISH_BLK']
    # Tail fin
    grid[19:22, 47:50] = C['WATER_T']

    apply_outline(grid, C['OUT'])
    return grid

# 9. THUNDERSTORM CLOUD (prod_nature_0009)
def draw_thunderstorm_cloud() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#030712"),
        'SKY_D':    hex_to_rgba("#0F172A"),
        'SKY_IND':  hex_to_rgba("#1E1B4B"),
        'CLOUD_DK': hex_to_rgba("#1F2937"),
        'CLOUD_M':  hex_to_rgba("#374151"),
        'CLOUD_L':  hex_to_rgba("#6B7280"),
        'CLOUD_W':  hex_to_rgba("#D1D5DB"),
        'BOLT_W':   hex_to_rgba("#FFFFFF"),
        'BOLT_YEL': hex_to_rgba("#FDE047"),
        'BOLT_AMB': hex_to_rgba("#F59E0B"),
        'RAIN':     hex_to_rgba("#38BDF8"),
        'HILL':     hex_to_rgba("#111827")
    }
    # Dark Stormy Sky background (r=0..64)
    for r in range(64):
        grid[r, :] = C['SKY_D'] if r < 36 else C['SKY_IND']

    # Distant Dark Hills at bottom (r=54..64)
    draw_ellipse(grid, 60, 24, 8, 30, C['HILL'])
    draw_ellipse(grid, 60, 50, 7, 24, C['HILL'])

    # Diagonal Sheets of Rain falling from cloud (r=32..56)
    for r in range(32, 58):
        for c in range(6, 60, 6):
            rc = c + (r - 32) // 3
            if 0 <= rc < 64 and (r + c) % 4 == 0:
                grid[r, rc] = C['RAIN']

    # Massive Cumulonimbus Storm Cloud billows (r=6..36, c=8..56)
    draw_ellipse(grid, 22, 32, 14, 22, C['CLOUD_DK'])
    draw_ellipse(grid, 18, 24, 10, 14, C['CLOUD_M'])
    draw_ellipse(grid, 16, 38, 9, 13, C['CLOUD_M'])
    draw_ellipse(grid, 14, 30, 8, 11, C['CLOUD_L'])
    draw_ellipse(grid, 12, 28, 5, 8, C['CLOUD_W'])
    # Dark underbelly of cloud
    grid[30:35, 12:52] = C['CLOUD_DK']

    # Brilliant Electric Lightning Bolt flashing from (26, 32) down to (56, 46)
    bolt_segments = [
        (26, 32, 32, 34),
        (32, 34, 31, 38),
        (31, 38, 40, 39),
        (40, 39, 39, 44),
        (39, 44, 48, 43),
        (48, 43, 46, 48),
        (46, 48, 56, 46)
    ]
    for r1, c1, r2, c2 in bolt_segments:
        steps = max(abs(r2 - r1), abs(c2 - c1)) + 1
        for s in range(steps):
            t = s / float(steps)
            br = int(r1 + t * (r2 - r1))
            bc = int(c1 + t * (c2 - c1))
            if 0 <= br < 64 and 0 <= bc < 64:
                grid[br, bc] = C['BOLT_W']
                if 0 <= bc - 1 < 64: grid[br, bc - 1] = C['BOLT_YEL']
                if 0 <= bc + 1 < 64: grid[br, bc + 1] = C['BOLT_AMB']

    apply_outline(grid, C['OUT'])
    return grid

# 10. RAINBOW MEADOW (prod_nature_0010)
def draw_rainbow_meadow() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C1A30"),
        'SKY_CY':   hex_to_rgba("#7DD3FC"),
        'SKY_B':    hex_to_rgba("#BAE6FD"),
        'R_RED':    hex_to_rgba("#EF4444"),
        'R_ORG':    hex_to_rgba("#F97316"),
        'R_YEL':    hex_to_rgba("#FACC15"),
        'R_GRN':    hex_to_rgba("#22C55E"),
        'R_BLU':    hex_to_rgba("#3B82F6"),
        'R_PUR':    hex_to_rgba("#A855F7"),
        'CLOUD':    hex_to_rgba("#FFFFFF"),
        'HILL_L':   hex_to_rgba("#86EFAC"),
        'HILL_M':   hex_to_rgba("#22C55E"),
        'HILL_D':   hex_to_rgba("#15803D"),
        'FLOWER':   hex_to_rgba("#F43F5E")
    }
    # Clear Sunny Sky (r=0..40)
    for r in range(40):
        grid[r, :] = C['SKY_CY'] if r < 20 else C['SKY_B']

    # Arching 6-color Rainbow (radii 22 to 34 centered at (46, 32))
    rainbow_colors = [
        (C['R_RED'], 34),
        (C['R_ORG'], 32),
        (C['R_YEL'], 30),
        (C['R_GRN'], 28),
        (C['R_BLU'], 26),
        (C['R_PUR'], 24)
    ]
    for r in range(4, 44):
        for c in range(4, 60):
            dist = np.sqrt((r - 46)**2 + (c - 32)**2)
            for color, rad_val in rainbow_colors:
                if abs(dist - rad_val) <= 1.0:
                    grid[r, c] = color

    # Fluffy Clouds anchoring the rainbow at left and right
    draw_ellipse(grid, 34, 12, 7, 10, C['CLOUD'])
    draw_ellipse(grid, 34, 52, 7, 10, C['CLOUD'])
    draw_ellipse(grid, 32, 16, 5, 7, C['CLOUD'])
    draw_ellipse(grid, 32, 48, 5, 7, C['CLOUD'])

    # Rolling Green Meadow Hills in foreground (r=38..64)
    draw_ellipse(grid, 52, 20, 14, 28, C['HILL_M'])
    draw_ellipse(grid, 54, 48, 12, 24, C['HILL_L'])
    draw_ellipse(grid, 58, 32, 10, 36, C['HILL_D'])

    # Wildflowers speckled across meadow
    for fr, fc in [(44, 22), (48, 14), (52, 28), (48, 44), (54, 50), (56, 36), (46, 54)]:
        draw_ellipse(grid, fr, fc, 1, 1, C['FLOWER'])

    apply_outline(grid, C['OUT'])
    return grid

NATURE_ARTWORKS = [
    ("prod_nature_0001", "Fuji Sunset",        "nature", draw_fuji_sunset),
    ("prod_nature_0002", "Northern Lights",    "nature", draw_northern_lights),
    ("prod_nature_0003", "Tropical Waterfall", "nature", draw_tropical_waterfall),
    ("prod_nature_0004", "Autumn Forest",      "nature", draw_autumn_forest),
    ("prod_nature_0005", "Desert Oasis",       "nature", draw_desert_oasis),
    ("prod_nature_0006", "Volcano Island",     "nature", draw_volcano_island),
    ("prod_nature_0007", "Snowy Alps",         "nature", draw_snowy_alps),
    ("prod_nature_0008", "Coral Reef",         "nature", draw_coral_reef),
    ("prod_nature_0009", "Thunderstorm Cloud", "nature", draw_thunderstorm_cloud),
    ("prod_nature_0010", "Rainbow Meadow",     "nature", draw_rainbow_meadow),
]
