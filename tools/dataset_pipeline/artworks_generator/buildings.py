"""
Buildings category artwork generators (prod_buildings_0001 to prod_buildings_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. COZY LIGHTHOUSE (prod_buildings_0001)
def draw_cozy_lighthouse() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#0F172A"),
        'SKY_DK':  hex_to_rgba("#1E1B4B"),
        'SKY_MID': hex_to_rgba("#312E81"),
        'SEA_DK':  hex_to_rgba("#0C4A6E"),
        'SEA_LGT': hex_to_rgba("#0284C7"),
        'WHITE':   hex_to_rgba("#F8FAFC"),
        'WHITE_S': hex_to_rgba("#94A3B8"),
        'RED':     hex_to_rgba("#DC2626"),
        'RED_S':   hex_to_rgba("#991B1B"),
        'GOLD_BRT':hex_to_rgba("#FEF08A"),
        'BEAM':    hex_to_rgba("#FDE047"),
        'BEAM_SFT':hex_to_rgba("#CA8A04"),
        'ROCK_L':  hex_to_rgba("#64748B"),
        'ROCK_D':  hex_to_rgba("#334155"),
        'GRASS':   hex_to_rgba("#4D7C0F")
    }
    for r in range(46):
        for c in range(64): grid[r, c] = C['SKY_DK'] if r < 24 else C['SKY_MID']

    for r in range(46, 64):
        for c in range(64): grid[r, c] = C['SEA_DK'] if (r + c) % 4 != 0 else C['SEA_LGT']

    for r in range(6, 26):
        for c in range(0, 30):
            dc = 30 - c
            dr = abs(r - (14 - dc * 0.15))
            if dr <= dc * 0.45:
                grid[r, c] = C['BEAM'] if dr <= dc * 0.2 else C['BEAM_SFT']

    for r in range(44, 64):
        for c in range(18, 64):
            if r >= 48 or (c >= 24 and r >= 45):
                grid[r, c] = C['ROCK_L'] if (r + c) % 3 == 0 else C['ROCK_D']

    for c in range(20, 60):
        grid[46, c] = C['GRASS']
        grid[47, c] = C['GRASS']

    for r in range(16, 48):
        hw = 3 + int((r - 16) * 0.08)
        for c in range(31 - hw, 31 + hw + 1):
            is_red = (r >= 22 and r < 30) or (r >= 38 and r < 46)
            if is_red: grid[r, c] = C['RED'] if c <= 31 else C['RED_S']
            else: grid[r, c] = C['WHITE'] if c <= 31 else C['WHITE_S']

    for r in range(11, 16):
        for c in range(28, 34): grid[r, c] = C['GOLD_BRT']
    grid[10, 29:33] = C['OUT']
    grid[9, 30:32] = C['OUT']
    grid[16, 27:35] = C['OUT']

    for r in range(40, 47):
        for c in range(38, 52): grid[r, c] = C['WHITE']

    for r in range(36, 40):
        w = (r - 36) * 2
        for c in range(45 - w - 2, 45 + w + 2):
            if 36 <= c < 54: grid[r, c] = C['RED']

    for r in range(42, 45):
        for c in range(42, 46): grid[r, c] = C['GOLD_BRT']

    for r, c in [(4, 8), (8, 18), (5, 42), (8, 52), (12, 60), (3, 58)]:
        grid[r, c] = C['WHITE']

    return grid

# 2. WINDMILL (prod_buildings_0002)
def draw_windmill() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#1F1810"),
        'SKY_BL':  hex_to_rgba("#BAE6FD"),
        'CLOUD':   hex_to_rgba("#FFFFFF"),
        'BRICK_L': hex_to_rgba("#FDE68A"),
        'BRICK_M': hex_to_rgba("#D97706"),
        'BRICK_D': hex_to_rgba("#92400E"),
        'ROOF':    hex_to_rgba("#451A03"),
        'SAIL_W':  hex_to_rgba("#F8FAFC"),
        'SAIL_GRD':hex_to_rgba("#78350F"),
        'DOOR':    hex_to_rgba("#78350F"),
        'TULIP_R': hex_to_rgba("#EF4444"),
        'TULIP_Y': hex_to_rgba("#FACC15"),
        'TULIP_P': hex_to_rgba("#A855F7"),
        'GRASS':   hex_to_rgba("#16A34A")
    }
    # Sky base (r=0..46)
    grid[:46, :] = C['SKY_BL']
    draw_ellipse(grid, 12, 14, 6, 10, C['CLOUD'])
    draw_ellipse(grid, 18, 52, 6, 9, C['CLOUD'])

    # Windmill Tapering Tower (r=20..50, c=24..40)
    for r in range(20, 50):
        t = (r - 20) / 30.0
        hw = int(6 + t * 5)
        for c in range(32 - hw, 32 + hw + 1):
            grid[r, c] = C['BRICK_L'] if c <= 30 else (C['BRICK_D'] if c >= 34 else C['BRICK_M'])

    # Conical Thatch Roof (r=14..20, c=24..40)
    for r in range(14, 21):
        hw = int((r - 14) * 1.2 + 2)
        for c in range(32 - hw, 32 + hw + 1):
            grid[r, c] = C['ROOF']

    # Door (r=42..49, c=30..34)
    draw_rect(grid, 42, 30, 49, 34, C['DOOR'])

    # 4 Large Cross Lattice Sails (centered at r=22, c=32, span 18px in 4 directions)
    cr, cc = 22, 32
    # Hub
    draw_ellipse(grid, cr, cc, 2, 2, C['SAIL_GRD'])
    for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        for dist in range(3, 20):
            sr = cr + dr * dist
            sc = cc + dc * dist
            if 0 <= sr < 64 and 0 <= sc < 64:
                grid[sr, sc] = C['SAIL_GRD']
                # Lattice sails
                if dr == 0:
                    for w in range(1, 4):
                        if 0 <= sr + w < 64: grid[sr + w, sc] = C['SAIL_W'] if sc % 2 == 0 else C['SAIL_GRD']
                else:
                    for w in range(1, 4):
                        if 0 <= sc + w < 64: grid[sr, sc + w] = C['SAIL_W'] if sr % 2 == 0 else C['SAIL_GRD']

    # Colorful Tulip field at bottom (r=50..64)
    grid[50:, :] = C['GRASS']
    tulip_colors = [C['TULIP_R'], C['TULIP_Y'], C['TULIP_P']]
    for r in range(52, 64, 3):
        for c in range(2, 62, 4):
            grid[r, c] = tulip_colors[(r + c) % 3]
            grid[r-1, c] = tulip_colors[(r + c) % 3]

    apply_outline(grid, C['OUT'])
    return grid

# 3. JAPANESE PAGODA (prod_buildings_0003)
def draw_japanese_pagoda() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#111827"),
        'MIST':    hex_to_rgba("#F1F5F9"),
        'ROOF_BLK':hex_to_rgba("#1F2937"),
        'ROOF_LGT':hex_to_rgba("#4B5563"),
        'WALL_W':  hex_to_rgba("#F8FAFC"),
        'PILLAR_R':hex_to_rgba("#DC2626"),
        'PILLAR_D':hex_to_rgba("#991B1B"),
        'FINIAL_G':hex_to_rgba("#FACC15"),
        'FINIAL_D':hex_to_rgba("#CA8A04"),
        'PINE_L':  hex_to_rgba("#16A34A"),
        'PINE_D':  hex_to_rgba("#14532D"),
        'STONE_D': hex_to_rgba("#334155")
    }
    # Soft mist background
    draw_ellipse(grid, 28, 32, 24, 28, C['MIST'])

    # Golden Spire Finial on top (r=6..14, c=32)
    draw_rect(grid, 6, 31, 14, 32, C['FINIAL_G'])
    grid[6:15, 33] = C['FINIAL_D']

    # 3 Flared Roof Tiers
    # Tier 1 (top: r=14..22, hw=12)
    # Tier 2 (middle: r=24..34, hw=16)
    # Tier 3 (bottom: r=36..48, hw=20)
    tiers = [
        (14, 8, 12, 18),
        (24, 10, 16, 28),
        (36, 12, 21, 40)
    ]
    for top_r, wall_h, roof_hw, base_r in tiers:
        # Wall box beneath roof
        draw_rect(grid, top_r + 4, 32 - roof_hw + 5, top_r + wall_h, 32 + roof_hw - 5, C['WALL_W'])
        # Red Pillars
        grid[top_r+4:top_r+wall_h+1, 32 - roof_hw + 5] = C['PILLAR_R']
        grid[top_r+4:top_r+wall_h+1, 32 + roof_hw - 5] = C['PILLAR_D']
        # Curved flared roof
        for r in range(top_r, top_r + 4):
            hw = roof_hw - (r - top_r) * 2
            draw_rect(grid, r, 32 - hw, r, 32 + hw, C['ROOF_BLK'])
            grid[r, 32 - hw:32] = C['ROOF_LGT']
        # Up-curved roof tips
        grid[top_r - 1, 32 - roof_hw - 1] = C['ROOF_BLK']
        grid[top_r - 1, 32 + roof_hw + 1] = C['ROOF_BLK']

    # Stone Base Foundation (r=48..56, c=10..54)
    draw_rect(grid, 48, 10, 56, 54, C['STONE_D'])

    # Flanking pine bonsai branches
    draw_ellipse(grid, 44, 8, 6, 8, C['PINE_L'])
    draw_ellipse(grid, 46, 56, 6, 8, C['PINE_D'])

    apply_outline(grid, C['OUT'])
    return grid

# 4. COZY WINTER CABIN (prod_buildings_0004)
def draw_cozy_winter_cabin() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#1C1917"),
        'NIGHT':   hex_to_rgba("#0C1527"),
        'STAR':    hex_to_rgba("#FFFFFF"),
        'SNOW_W':  hex_to_rgba("#F8FAFC"),
        'SNOW_S':  hex_to_rgba("#CBD5E1"),
        'LOG_L':   hex_to_rgba("#A87146"),
        'LOG_M':   hex_to_rgba("#784C28"),
        'LOG_D':   hex_to_rgba("#523218"),
        'CHIMNEY': hex_to_rgba("#57534E"),
        'SMOKE':   hex_to_rgba("#E2E8F0"),
        'WINDOW_L':hex_to_rgba("#FEF08A"),
        'WINDOW_O':hex_to_rgba("#F59E0B"),
        'DOOR':    hex_to_rgba("#3F2411"),
        'PINE_S':  hex_to_rgba("#064E3B")
    }
    # Winter night sky (r=0..38)
    grid[:40, :] = C['NIGHT']
    for r, c in [(6, 12), (10, 24), (5, 48), (8, 56), (14, 5)]:
        grid[r, c] = C['STAR']

    # Snow-covered Pine Trees framing background
    for c in range(0, 16):
        h = (16 - c) * 2
        draw_rect(grid, 40 - h, c, 44, c, C['PINE_S'])
        if c % 2 == 0: grid[40 - h:40 - h + 3, c] = C['SNOW_W']
    for c in range(48, 64):
        h = (c - 48) * 2
        draw_rect(grid, 40 - h, c, 44, c, C['PINE_S'])
        if c % 2 == 0: grid[40 - h:40 - h + 3, c] = C['SNOW_W']

    # Fieldstone Chimney with curling smoke (r=10..26, c=42..46)
    draw_rect(grid, 18, 42, 28, 46, C['CHIMNEY'])
    draw_ellipse(grid, 14, 46, 3, 3, C['SMOKE'])
    draw_ellipse(grid, 9, 49, 4, 4, C['SMOKE'])
    draw_ellipse(grid, 5, 54, 3, 4, C['SMOKE'])

    # Log Cabin Walls (r=28..50, c=16..48)
    for r in range(28, 51):
        for c in range(16, 49):
            grid[r, c] = C['LOG_M']
            if r % 4 == 0: grid[r, c] = C['LOG_D']
            elif r % 4 == 1: grid[r, c] = C['LOG_L']

    # Pitched Roof with Thick Snow Blanket (r=16..28, c=12..52)
    for r in range(16, 29):
        w = (r - 16) * 3
        draw_rect(grid, r, 32 - w, r, 32 + w, C['SNOW_W'])
        grid[r, 32:32 + w + 1] = C['SNOW_S']

    # Glowing Warm Windows (r=34..40, c=20..26 and c=38..44)
    draw_rect(grid, 34, 20, 40, 26, C['WINDOW_L'])
    grid[37:41, 20:27] = C['WINDOW_O']
    draw_rect(grid, 34, 38, 40, 44, C['WINDOW_L'])
    grid[37:41, 38:45] = C['WINDOW_O']

    # Wooden Door (r=36..50, c=29..35)
    draw_rect(grid, 36, 29, 50, 35, C['DOOR'])
    grid[43, 34] = C['WINDOW_L'] # brass knob

    # Deep Snow bank in foreground (r=48..64)
    draw_ellipse(grid, 56, 32, 8, 30, C['SNOW_W'])
    grid[58:, :] = C['SNOW_S']

    apply_outline(grid, C['OUT'])
    return grid

# 5. MEDIEVAL CASTLE (prod_buildings_0005)
def draw_medieval_castle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#0F172A"),
        'SKY_BL':  hex_to_rgba("#E0F2FE"),
        'STONE_L': hex_to_rgba("#94A3B8"),
        'STONE_M': hex_to_rgba("#64748B"),
        'STONE_D': hex_to_rgba("#334155"),
        'ROOF_BL': hex_to_rgba("#1D4ED8"),
        'ROOF_DK': hex_to_rgba("#1E3A8A"),
        'FLAG_BL': hex_to_rgba("#2563EB"),
        'GATE_WOD':hex_to_rgba("#78350F"),
        'GATE_IRON':hex_to_rgba("#0F172A"),
        'HILL_L':  hex_to_rgba("#22C55E"),
        'HILL_D':  hex_to_rgba("#15803D"),
        'WINDOW_Y':hex_to_rgba("#FDE047")
    }
    # Sky base
    grid[:48, :] = C['SKY_BL']

    # Green Hill base (r=46..64)
    draw_ellipse(grid, 56, 32, 12, 34, C['HILL_L'])
    grid[54:, :] = C['HILL_D']

    # Central Keep Tower (r=18..48, c=22..42)
    draw_rect(grid, 18, 22, 48, 42, C['STONE_M'])
    grid[18:49, 22:32] = C['STONE_L']
    # Crenellations atop keep
    for c in range(22, 43, 4):
        draw_rect(grid, 15, c, 18, c+2, C['STONE_M'])

    # Left Tower (cylindrical: r=14..48, c=12..22)
    draw_rect(grid, 16, 12, 48, 22, C['STONE_M'])
    grid[16:49, 12:17] = C['STONE_L']
    # Conical blue roof on left tower (r=6..16, c=10..24)
    for r in range(6, 16):
        w = (r - 6)
        draw_rect(grid, r, 17 - w, r, 17 + w, C['ROOF_BL'])
        grid[r, 17:17 + w + 1] = C['ROOF_DK']
    # Blue Flag
    draw_rect(grid, 3, 17, 6, 17, C['OUT'])
    draw_rect(grid, 3, 18, 5, 23, C['FLAG_BL'])

    # Right Tower (r=14..48, c=42..52)
    draw_rect(grid, 16, 42, 48, 52, C['STONE_M'])
    grid[16:49, 42:47] = C['STONE_L']
    # Conical blue roof on right tower
    for r in range(6, 16):
        w = (r - 6)
        draw_rect(grid, r, 47 - w, r, 47 + w, C['ROOF_BL'])
        grid[r, 47:47 + w + 1] = C['ROOF_DK']
    draw_rect(grid, 3, 47, 6, 47, C['OUT'])
    draw_rect(grid, 3, 48, 5, 53, C['FLAG_BL'])

    # Arched Portcullis Gate in center (r=36..48, c=28..36)
    draw_ellipse(grid, 38, 32, 6, 4, C['GATE_IRON'])
    draw_rect(grid, 38, 28, 48, 36, C['GATE_WOD'])
    # Iron portcullis grill
    for r in range(36, 49, 3): grid[r, 28:37] = C['GATE_IRON']
    for c in range(29, 36, 2): grid[36:49, c] = C['GATE_IRON']

    # Slit arrow windows
    for r, c in [(24, 17), (32, 17), (24, 47), (32, 47), (22, 32)]:
        draw_rect(grid, r, c, r+3, c+1, C['WINDOW_Y'])

    apply_outline(grid, C['OUT'])
    return grid

# 6. RED BARN (prod_buildings_0006)
def draw_red_barn() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0608"),
        'SKY_CY':   hex_to_rgba("#BAE6FD"),
        'GRASS_L':  hex_to_rgba("#86EFAC"),
        'GRASS_M':  hex_to_rgba("#22C55E"),
        'BARN_R':   hex_to_rgba("#DC2626"),
        'BARN_D':   hex_to_rgba("#991B1B"),
        'ROOF_L':   hex_to_rgba("#64748B"),
        'ROOF_D':   hex_to_rgba("#334155"),
        'TRIM_W':   hex_to_rgba("#FFFFFF"),
        'SILO_L':   hex_to_rgba("#CBD5E1"),
        'SILO_D':   hex_to_rgba("#94A3B8"),
        'FENCE':    hex_to_rgba("#F8FAFC")
    }
    # Clear Country Sky (r=0..36)
    for r in range(36):
        grid[r, :] = C['SKY_CY']

    # Rolling Pasture Hill (r=44..64)
    draw_ellipse(grid, 54, 32, 10, 34, C['GRASS_M'])
    grid[44:50, 0:64] = C['GRASS_L']

    # Cylindrical Grain Silo on right (r=18..46, c=44..54)
    draw_rect(grid, 22, 44, 46, 54, C['SILO_L'])
    grid[22:47, 49:55] = C['SILO_D']
    draw_ellipse(grid, 22, 49, 4, 5, C['SILO_L']) # domed cap

    # Red Barn Gambrel Roof (r=16..30, c=10..44)
    for r in range(16, 30):
        t = (r - 16) / 14.0
        hw = int(6 + t * 11)
        draw_rect(grid, r, 27 - hw, r, 27 + hw, C['ROOF_L'])
        grid[r, 27:27 + hw + 1] = C['ROOF_D']

    # Red Barn Main Wooden Walls (r=30..50, c=10..44)
    draw_rect(grid, 30, 10, 50, 44, C['BARN_R'])
    grid[30:51, 27:45] = C['BARN_D']

    # White Trim Trim & Cross X-Brace Doors (r=38..50, c=21..33)
    draw_rect(grid, 38, 21, 50, 33, C['BARN_D'])
    draw_rect(grid, 38, 21, 50, 22, C['TRIM_W'])
    draw_rect(grid, 38, 32, 50, 33, C['TRIM_W'])
    draw_rect(grid, 38, 21, 39, 33, C['TRIM_W'])
    # X braces
    for i in range(12):
        grid[38 + i, 22 + i] = C['TRIM_W']
        grid[38 + i, 32 - i] = C['TRIM_W']

    # White Picket Fence in foreground (r=50..56, c=4..24)
    for c in range(6, 24, 4):
        draw_rect(grid, 50, c, 56, c + 1, C['FENCE'])
    draw_rect(grid, 52, 4, 53, 24, C['FENCE'])

    apply_outline(grid, C['OUT'])
    return grid

# 7. PYRAMIDS OF GIZA (prod_buildings_0007)
def draw_pyramids_of_giza() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'SKY_AMB':  hex_to_rgba("#FED7AA"),
        'SUN_YEL':  hex_to_rgba("#FEF08A"),
        'DUNE_L':   hex_to_rgba("#FBBF24"),
        'DUNE_M':   hex_to_rgba("#F59E0B"),
        'DUNE_D':   hex_to_rgba("#D97706"),
        'PYR_SUN':  hex_to_rgba("#FDE68A"),
        'PYR_MID':  hex_to_rgba("#D97706"),
        'PYR_SHD':  hex_to_rgba("#78350F"),
        'PYR_CAP':  hex_to_rgba("#FEF08A"),
        'CAMEL':    hex_to_rgba("#451A03")
    }
    # Warm Desert Twilight Sky (r=0..38)
    for r in range(38):
        grid[r, :] = C['SKY_AMB']

    # Blazing Sun in top-left (r=8, c=14, rad=5)
    draw_ellipse(grid, 8, 14, 5, 5, C['SUN_YEL'])

    # Great Pyramid of Khufu (apex at r=14, c=26)
    for r in range(14, 46):
        c_left = int(26 - (r - 14) * 0.75)
        c_ridge = int(26 + (r - 14) * 0.15)
        c_right = int(26 + (r - 14) * 0.9)
        # Sunlit left face
        draw_rect(grid, r, max(0, c_left), r, c_ridge, C['PYR_SUN'])
        # Shadowed right face
        draw_rect(grid, r, c_ridge, r, min(64, c_right), C['PYR_SHD'])

    # Khafre Pyramid behind on right (apex at r=20, c=46)
    for r in range(20, 44):
        c_left = int(46 - (r - 20) * 0.7)
        c_ridge = int(46 + (r - 20) * 0.1)
        c_right = int(46 + (r - 20) * 0.8)
        if r < 25:
            draw_rect(grid, r, c_left, r, c_ridge, C['PYR_CAP'])
        else:
            draw_rect(grid, r, c_left, r, c_ridge, C['PYR_MID'])
        draw_rect(grid, r, c_ridge, r, min(64, c_right), C['PYR_SHD'])

    # Rolling Golden Sand Dunes in foreground (r=42..64)
    draw_ellipse(grid, 54, 20, 10, 30, C['DUNE_L'])
    draw_ellipse(grid, 56, 48, 8, 26, C['DUNE_M'])
    grid[54:64, 0:64] = C['DUNE_D']
    grid[46:54, 8:48] = C['DUNE_L']

    # Small Camel Caravan silhouette traversing dune ridge (r=46..52, c=14..36)
    camels = [(48, 18), (49, 26), (50, 34)]
    for cr, cc in camels:
        draw_rect(grid, cr, cc - 2, cr + 2, cc + 2, C['CAMEL'])
        grid[cr - 2, cc + 2] = C['CAMEL'] # head
        grid[cr - 1, cc] = C['CAMEL'] # hump
        grid[cr + 3, cc - 1] = C['CAMEL'] # leg
        grid[cr + 3, cc + 1] = C['CAMEL'] # leg

    apply_outline(grid, C['OUT'])
    return grid

# 8. TAJ MAHAL (prod_buildings_0008)
def draw_taj_mahal() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C1A30"),
        'SKY_PK':   hex_to_rgba("#FCE7F3"),
        'SKY_B':    hex_to_rgba("#E0F2FE"),
        'MARBLE_W': hex_to_rgba("#FFFFFF"),
        'MARBLE_S': hex_to_rgba("#CBD5E1"),
        'MARBLE_D': hex_to_rgba("#94A3B8"),
        'DOME_G':   hex_to_rgba("#FDE047"),
        'ARCH_D':   hex_to_rgba("#334155"),
        'POOL_T':   hex_to_rgba("#38BDF8"),
        'POOL_D':   hex_to_rgba("#0284C7"),
        'GARDEN':   hex_to_rgba("#16A34A")
    }
    # Dawn Pastel Sky (r=0..38)
    for r in range(38):
        grid[r, :] = C['SKY_PK'] if r < 18 else C['SKY_B']

    # Marble Base Plinth Platform (r=32..38, c=8..56)
    draw_rect(grid, 32, 8, 38, 56, C['MARBLE_S'])
    grid[32, 8:57] = C['MARBLE_W']

    # Main Central Mausoleum Building (r=18..34, c=20..44)
    draw_rect(grid, 18, 20, 34, 44, C['MARBLE_W'])
    grid[18:35, 32:45] = C['MARBLE_S']

    # Central Grand Iwan Arch (r=22..34, c=28..36)
    draw_ellipse(grid, 24, 32, 4, 4, C['ARCH_D'])
    draw_rect(grid, 24, 28, 34, 36, C['ARCH_D'])

    # Iconic Central Onion Dome (r=8..20, c=26..38)
    draw_ellipse(grid, 14, 32, 6, 6, C['MARBLE_W'])
    grid[12:18, 32:38] = C['MARBLE_S']
    # Brass finial spire
    grid[6:10, 32] = C['DOME_G']

    # Flanking smaller domes (c=23 and c=41)
    draw_ellipse(grid, 17, 23, 3, 3, C['MARBLE_W'])
    draw_ellipse(grid, 17, 41, 3, 3, C['MARBLE_S'])

    # 4 Corner Minarets (left minaret c=10..12, right minaret c=52..54, r=10..34)
    for mc in [10, 52]:
        draw_rect(grid, 12, mc, 34, mc + 2, C['MARBLE_W'])
        grid[12:35, mc + 2] = C['MARBLE_S']
        # Minaret dome top
        draw_ellipse(grid, 10, mc + 1, 2, 2, C['MARBLE_W'])
        grid[8, mc + 1] = C['DOME_G']

    # Green Charbagh Garden lawns (r=38..64, c=0..64)
    draw_rect(grid, 38, 0, 63, 63, C['GARDEN'])

    # Central Reflecting Water Pool (r=38..64, c=22..42)
    draw_rect(grid, 38, 22, 63, 42, C['POOL_T'])
    grid[44:64, 26:38] = C['POOL_D']
    # Soft reflection of dome
    grid[42:50, 30:34] = C['MARBLE_S']

    apply_outline(grid, C['OUT'])
    return grid

# 9. LONDON BIG BEN (prod_buildings_0009)
def draw_london_big_ben() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#030712"),
        'SKY_NAVY': hex_to_rgba("#0F172A"),
        'SKY_IND':  hex_to_rgba("#1E1B4B"),
        'TOWER_L':  hex_to_rgba("#D97706"),
        'TOWER_M':  hex_to_rgba("#B45309"),
        'TOWER_D':  hex_to_rgba("#78350F"),
        'SPIRE_D':  hex_to_rgba("#334155"),
        'GOLD_SPR': hex_to_rgba("#FACC15"),
        'CLOCK_W':  hex_to_rgba("#FEF08A"),
        'CLOCK_H':  hex_to_rgba("#000000"),
        'BRIDGE_L': hex_to_rgba("#64748B"),
        'BRIDGE_D': hex_to_rgba("#334155"),
        'LAMP_GL':  hex_to_rgba("#FDE047")
    }
    # London Twilight Sky (r=0..64)
    for r in range(64):
        grid[r, :] = C['SKY_NAVY'] if r < 32 else C['SKY_IND']

    # Tall Gothic Elizabeth Tower (c=22..38, r=4..52)
    draw_rect(grid, 18, 22, 52, 38, C['TOWER_M'])
    grid[18:53, 22:30] = C['TOWER_L']
    grid[18:53, 33:39] = C['TOWER_D']

    # Gothic Spire Roof at top (r=4..18, c=24..36)
    for r in range(4, 18):
        hw = int((r - 4) * 0.45)
        draw_rect(grid, r, 30 - hw, r, 30 + hw, C['SPIRE_D'])
        grid[r, 30] = C['GOLD_SPR']

    # Glowing Circular Clock Face (center r=24, c=30, rad=5)
    draw_ellipse(grid, 24, 30, 5, 5, C['CLOCK_W'])
    # Clock hands pointing to 10:10
    grid[24, 30] = C['CLOCK_H']
    grid[22, 28] = C['CLOCK_H']
    grid[21, 33] = C['CLOCK_H']

    # Vertical Gothic Tracery Louvers (r=32..48)
    for c in [25, 29, 33, 35]:
        draw_rect(grid, 32, c, 48, c, C['TOWER_D'])

    # Victorian Westminster Stone Bridge across bottom (r=50..64, c=0..64)
    draw_rect(grid, 52, 0, 63, 63, C['BRIDGE_L'])
    grid[56:64, 0:64] = C['BRIDGE_D']

    # Victorian Gas Lamp Post on Bridge at left (r=38..52, c=8..12)
    draw_rect(grid, 42, 9, 52, 10, C['OUT'])
    draw_ellipse(grid, 40, 10, 3, 3, C['LAMP_GL'])
    grid[40, 10] = C['CLOCK_W']

    apply_outline(grid, C['OUT'])
    return grid

# 10. TORII GATE SHRINE (prod_buildings_0010)
def draw_torii_gate_shrine() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0608"),
        'SKY_OR':   hex_to_rgba("#FED7AA"),
        'SKY_RO':   hex_to_rgba("#FBCFE8"),
        'WATER_T':  hex_to_rgba("#38BDF8"),
        'WATER_D':  hex_to_rgba("#0369A1"),
        'GATE_RED': hex_to_rgba("#DC2626"),
        'GATE_DK':  hex_to_rgba("#991B1B"),
        'GATE_BLK': hex_to_rgba("#0F172A"),
        'MAPLE_R':  hex_to_rgba("#EA580C"),
        'MAPLE_Y':  hex_to_rgba("#FACC15"),
        'LANTERN':  hex_to_rgba("#64748B"),
        'LAN_GLW':  hex_to_rgba("#FEF08A")
    }
    # Japanese Sunset Sky (r=0..40)
    for r in range(40):
        grid[r, :] = C['SKY_OR'] if r < 20 else C['SKY_RO']

    # Calm Water of the Inland Sea (r=40..64)
    for r in range(40, 64):
        grid[r, :] = C['WATER_T'] if r < 52 else C['WATER_D']

    # Vermilion Torii Gate (floating in water: r=14..52, c=12..52)
    # Dual Main Cylindrical Pillars (c=20..23 and c=40..43, r=16..52)
    draw_rect(grid, 16, 20, 52, 23, C['GATE_RED'])
    grid[16:53, 23] = C['GATE_DK']
    draw_rect(grid, 16, 40, 52, 43, C['GATE_RED'])
    grid[16:53, 43] = C['GATE_DK']

    # Black lacquered bases in water (r=48..53)
    draw_rect(grid, 48, 19, 53, 24, C['GATE_BLK'])
    draw_rect(grid, 48, 39, 53, 44, C['GATE_BLK'])

    # Upper Kasagi Curved Crossbeam (r=12..16, c=10..54)
    draw_rect(grid, 13, 10, 16, 54, C['GATE_RED'])
    # Black top cap with upward curved tips
    draw_rect(grid, 12, 8, 14, 56, C['GATE_BLK'])
    grid[11, 8] = C['GATE_BLK']
    grid[11, 55] = C['GATE_BLK']

    # Lower Shimagi Straight Crossbeam (r=20..23, c=14..50)
    draw_rect(grid, 20, 14, 23, 50, C['GATE_RED'])
    grid[23, 14:51] = C['GATE_DK']

    # Central Shrine Tablet between beams (r=16..20, c=30..33)
    draw_rect(grid, 16, 30, 20, 33, C['GATE_BLK'])

    # Torii Gate Water Reflection (r=52..62)
    for r in range(53, 62):
        if (r) % 2 == 0:
            grid[r, 20:24] = C['GATE_DK']
            grid[r, 40:44] = C['GATE_DK']

    # Overhanging Autumn Red Maple Branch in top-right corner (r=2..18, c=42..62)
    for mr, mc in [(4, 54), (6, 48), (8, 58), (12, 52), (14, 60), (10, 46)]:
        draw_ellipse(grid, mr, mc, 3, 3, C['MAPLE_R'])
        grid[mr, mc] = C['MAPLE_Y']

    # Stone Toro Lantern on left rock (r=42..54, c=4..12)
    draw_rect(grid, 46, 5, 52, 11, C['LANTERN'])
    draw_ellipse(grid, 44, 8, 2, 2, C['LAN_GLW'])

    apply_outline(grid, C['OUT'])
    return grid

BUILDINGS_ARTWORKS = [
    ("prod_buildings_0001", "Cozy Lighthouse",     "buildings", draw_cozy_lighthouse),
    ("prod_buildings_0002", "Windmill",            "buildings", draw_windmill),
    ("prod_buildings_0003", "Japanese Pagoda",     "buildings", draw_japanese_pagoda),
    ("prod_buildings_0004", "Cozy Winter Cabin",   "buildings", draw_cozy_winter_cabin),
    ("prod_buildings_0005", "Medieval Castle",     "buildings", draw_medieval_castle),
    ("prod_buildings_0006", "Red Barn",            "buildings", draw_red_barn),
    ("prod_buildings_0007", "Pyramids of Giza",     "buildings", draw_pyramids_of_giza),
    ("prod_buildings_0008", "Taj Mahal",            "buildings", draw_taj_mahal),
    ("prod_buildings_0009", "London Big Ben",      "buildings", draw_london_big_ben),
    ("prod_buildings_0010", "Torii Gate Shrine",   "buildings", draw_torii_gate_shrine),
]
