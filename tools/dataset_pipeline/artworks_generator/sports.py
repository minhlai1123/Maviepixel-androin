"""
Sports category artwork generators (prod_sports_0001 to prod_sports_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. RETRO SKATEBOARD (prod_sports_0001)
def draw_retro_skateboard() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#111827"),
        'CYAN':     hex_to_rgba("#06B6D4"),
        'BLUE':     hex_to_rgba("#0284C7"),
        'MAGENTA':  hex_to_rgba("#EC4899"),
        'PURPLE':   hex_to_rgba("#9333EA"),
        'YELLOW':   hex_to_rgba("#FACC15"),
        'ORANGE':   hex_to_rgba("#F97316"),
        'LIME':     hex_to_rgba("#84CC16"),
        'LIME_D':   hex_to_rgba("#4D7C0F"),
        'SILVER':   hex_to_rgba("#E2E8F0"),
        'SILVER_D': hex_to_rgba("#64748B"),
    }
    center_r, center_c = 32, 32
    cos_a = np.cos(np.radians(-40))
    sin_a = np.sin(np.radians(-40))

    for r in range(64):
        for c in range(64):
            dr = r - center_r
            dc = c - center_c
            u = dc * cos_a + dr * sin_a
            v = -dc * sin_a + dr * cos_a
            if abs(u) <= 24 and abs(v) <= 6:
                if abs(u) > 20 and (abs(u) - 20)**2 + v**2 > 36: continue
                if u < -10: grid[r, c] = C['CYAN'] if v <= 0 else C['BLUE']
                elif u < 0: grid[r, c] = C['MAGENTA'] if v <= 0 else C['PURPLE']
                elif u < 10: grid[r, c] = C['ORANGE'] if v <= 0 else C['YELLOW']
                else: grid[r, c] = C['CYAN'] if v <= 0 else C['BLUE']

    for u_pos in [-14, 14]:
        for v_pos in [-8, 8]:
            wr = int(center_r + u_pos * sin_a + v_pos * cos_a)
            wc = int(center_c + u_pos * cos_a - v_pos * sin_a)
            for dr in range(-3, 4):
                for dc in range(-3, 4):
                    if dr*dr + dc*dc <= 9 and 0 <= wr+dr < 64 and 0 <= wc+dc < 64:
                        grid[wr+dr, wc+dc] = C['LIME'] if dr <= 0 else C['LIME_D']
                        if dr == 0 and dc == 0: grid[wr+dr, wc+dc] = C['SILVER']

        tr1_r = int(center_r + u_pos * sin_a - 6 * cos_a)
        tr1_c = int(center_c + u_pos * cos_a + 6 * sin_a)
        tr2_r = int(center_r + u_pos * sin_a + 6 * cos_a)
        tr2_c = int(center_c + u_pos * cos_a - 6 * sin_a)
        steps = 12
        for s in range(steps + 1):
            t = s / steps
            tr = int(tr1_r + t * (tr2_r - tr1_r))
            tc = int(tr1_c + t * (tr2_c - tr1_c))
            if 0 <= tr < 64 and 0 <= tc < 64:
                grid[tr, tc] = C['SILVER']
                if 0 <= tr+1 < 64: grid[tr+1, tc] = C['SILVER_D']

    apply_outline(grid, C['OUT'])
    return grid

# 2. RETRO ROLLER SKATE (prod_sports_0002)
def draw_retro_roller_skate() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#111827"),
        'BOOT_L':   hex_to_rgba("#2DD4BF"),
        'BOOT_M':   hex_to_rgba("#0D9488"),
        'BOOT_D':   hex_to_rgba("#115E59"),
        'LACE_P':   hex_to_rgba("#F472B6"),
        'LACE_BRT': hex_to_rgba("#EC4899"),
        'SOLE':     hex_to_rgba("#475569"),
        'PLATE_M':  hex_to_rgba("#E2E8F0"),
        'WHEEL_Y':  hex_to_rgba("#FACC15"),
        'WHEEL_D':  hex_to_rgba("#CA8A04"),
        'STOPPER':  hex_to_rgba("#EF4444"),
        'COLLAR_W': hex_to_rgba("#FFFFFF"),
        'HEEL':     hex_to_rgba("#334155")
    }
    # High-top boot facing left (r=16..46, c=14..52)
    # Ankle collar (r=16..24, c=32..46)
    draw_ellipse(grid, 20, 39, 4, 7, C['COLLAR_W'])
    # Ankle body
    draw_rect(grid, 20, 32, 40, 48, C['BOOT_M'])
    grid[20:41, 44:49] = C['BOOT_D']
    grid[20:41, 32:36] = C['BOOT_L']

    # Foot vamp & toe (r=32..44, c=16..48)
    for r in range(32, 45):
        t = (r - 32) / 12.0
        c1 = int(24 - t * 8)
        draw_rect(grid, r, c1, r, 48, C['BOOT_M'])
        grid[r, c1:c1+3] = C['BOOT_L']

    # Pink Laces criss-crossing up the front (c=24..34)
    for r in range(24, 40, 4):
        grid[r, 26:34] = C['LACE_P']
        grid[r+1, 28:32] = C['LACE_BRT']

    # Heel & Sole (r=44..48, c=16..50)
    draw_rect(grid, 44, 16, 46, 50, C['SOLE'])
    draw_rect(grid, 46, 42, 49, 49, C['HEEL'])

    # Metal Truck Plate (r=48..51, c=18..46)
    draw_rect(grid, 48, 18, 50, 46, C['PLATE_M'])

    # Toe Stopper on front left (r=48..54, c=12..16)
    draw_ellipse(grid, 51, 14, 3, 3, C['STOPPER'])

    # 2 Visible Quad Wheels (front wheel c=22, rear wheel c=42, r=54)
    for wc in [22, 42]:
        draw_ellipse(grid, 54, wc, 6, 6, C['WHEEL_Y'])
        draw_ellipse(grid, 54, wc, 3, 3, C['WHEEL_D'])
        draw_ellipse(grid, 54, wc, 1, 1, C['PLATE_M'])

    apply_outline(grid, C['OUT'])
    return grid

# 3. BASKETBALL HOOP (prod_sports_0003)
def draw_basketball_hoop() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#18181B"),
        'BOARD_W':  hex_to_rgba("#FFFFFF"),
        'BOARD_S':  hex_to_rgba("#E4E4E7"),
        'TARGET_R': hex_to_rgba("#DC2626"),
        'RIM_ORG':  hex_to_rgba("#EA580C"),
        'RIM_D':    hex_to_rgba("#9A3412"),
        'NET_W':    hex_to_rgba("#F8FAFC"),
        'NET_S':    hex_to_rgba("#CBD5E1"),
        'BALL_L':   hex_to_rgba("#F97316"),
        'BALL_M':   hex_to_rgba("#EA580C"),
        'BALL_D':   hex_to_rgba("#C2410C"),
        'BALL_RIB': hex_to_rgba("#1C1917"),
        'POLE':     hex_to_rgba("#52525B")
    }
    # Backboard (white with red target square: r=10..32, c=10..42)
    draw_rect(grid, 10, 10, 32, 42, C['BOARD_W'])
    draw_rect(grid, 10, 10, 12, 42, C['TARGET_R'])
    draw_rect(grid, 30, 10, 32, 42, C['TARGET_R'])
    draw_rect(grid, 10, 10, 32, 12, C['TARGET_R'])
    draw_rect(grid, 10, 40, 32, 42, C['TARGET_R'])
    # Inner target square
    draw_rect(grid, 20, 20, 30, 32, C['TARGET_R'])
    draw_rect(grid, 22, 22, 28, 30, C['BOARD_W'])

    # Orange Rim (r=32..35, c=24..48)
    draw_ellipse(grid, 33, 36, 2, 12, C['RIM_ORG'])
    grid[34, 25:48] = C['RIM_D']

    # Net hanging down (r=35..52, tapering from c=25..47 down to c=30..42)
    for r in range(35, 52):
        t = (r - 35) / 17.0
        c1 = int(25 + t * 5)
        c2 = int(47 - t * 5)
        for c in range(c1, c2):
            if (r + c) % 3 == 0 or (r - c) % 3 == 0:
                grid[r, c] = C['NET_W']
            else:
                grid[r, c] = C['NET_S']

    # Basketball flying toward rim (centered at r=24, c=48, rad=8)
    br, bc = 24, 48
    draw_ellipse(grid, br, bc, 8, 8, C['BALL_M'])
    draw_ellipse(grid, br - 2, bc - 2, 5, 5, C['BALL_L'])
    # Basketball black ribbing lines
    draw_ellipse(grid, br, bc, 8, 1, C['BALL_RIB'])
    draw_ellipse(grid, br, bc, 1, 8, C['BALL_RIB'])

    apply_outline(grid, C['OUT'])
    return grid

# 4. SURFBOARD WAVE (prod_sports_0004)
def draw_surfboard_wave() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#042F2E"),
        'SEA_DP':   hex_to_rgba("#083344"),
        'SEA_M':    hex_to_rgba("#0E7490"),
        'SEA_CY':   hex_to_rgba("#06B6D4"),
        'SEA_LGT':  hex_to_rgba("#22D3EE"),
        'FOAM_W':   hex_to_rgba("#FFFFFF"),
        'FOAM_S':   hex_to_rgba("#E0F2FE"),
        'SURF_Y':   hex_to_rgba("#FACC15"),
        'SURF_O':   hex_to_rgba("#F97316"),
        'SURF_R':   hex_to_rgba("#EF4444"),
        'SPRAY':    hex_to_rgba("#BAE6FD"),
        'SUN':      hex_to_rgba("#FEF08A"),
        'FIN':      hex_to_rgba("#1F2937")
    }
    # Sun & sky in background
    draw_ellipse(grid, 16, 50, 10, 10, C['SUN'])

    # Giant Barrel Wave curling over from left (r=10..56, c=0..54)
    for r in range(64):
        for c in range(64):
            # Barrel arch
            dr = r - 28
            dc = c - 24
            dist = np.sqrt(dr*dr + dc*dc)
            if dist <= 26:
                if dist <= 14 and r > 20: grid[r, c] = C['SEA_CY']
                elif dist <= 20: grid[r, c] = C['SEA_M']
                else: grid[r, c] = C['SEA_DP']
            elif r >= 44:
                grid[r, c] = C['SEA_DP'] if (r + c) % 4 != 0 else C['SEA_LGT']

    # Curled Wave Crest with white spray foam (r=8..20, c=16..38)
    for c in range(16, 40):
        cr = int(12 + np.sin(c * 0.2) * 4)
        draw_ellipse(grid, cr, c, 3, 3, C['FOAM_W'])
        grid[cr+2, c] = C['FOAM_S']

    # Spray specks drifting off wave
    for r, c in [(8, 42), (11, 46), (14, 50), (6, 38), (10, 52)]:
        grid[r, c] = C['SPRAY']

    # Surfboard riding inside the barrel (angled at r=34..42, c=24..46)
    for t in range(-12, 13):
        sr = int(38 + t * 0.4)
        sc = int(32 + t * 0.9)
        if 0 <= sr < 64 and 0 <= sc < 64:
            draw_ellipse(grid, sr, sc, 2, 2, C['SURF_Y'])
            if t < -4: grid[sr, sc] = C['SURF_O']
            elif t > 4: grid[sr, sc] = C['SURF_R']

    apply_outline(grid, C['OUT'])
    return grid

# 5. BOXING GLOVES (prod_sports_0005)
def draw_boxing_gloves() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0A0A"),
        'LACE_W':   hex_to_rgba("#FFFFFF"),
        'LACE_S':   hex_to_rgba("#E2E8F0"),
        'GLV_LGT':  hex_to_rgba("#F87171"),
        'GLV_BRT':  hex_to_rgba("#EF4444"),
        'GLV_MID':  hex_to_rgba("#DC2626"),
        'GLV_DRK':  hex_to_rgba("#B91C1C"),
        'GLV_DEP':  hex_to_rgba("#7F1D1D"),
        'CUFF_W':   hex_to_rgba("#F1F5F9"),
        'CUFF_S':   hex_to_rgba("#94A3B8"),
        'STITCH':   hex_to_rgba("#450A0A")
    }
    # Hanging Laces loop from top nail (r=6, c=32)
    grid[6:18, 31] = C['LACE_W']
    grid[6:18, 33] = C['LACE_W']

    # Left Glove (centered r=36, c=24)
    # Cuff
    draw_rect(grid, 22, 20, 27, 30, C['CUFF_W'])
    grid[26:28, 20:31] = C['CUFF_S']
    # Palm & Thumb
    draw_ellipse(grid, 34, 23, 11, 10, C['GLV_MID'])
    draw_ellipse(grid, 31, 21, 8, 7, C['GLV_BRT'])
    draw_ellipse(grid, 29, 20, 4, 4, C['GLV_LGT']) # shine
    draw_ellipse(grid, 38, 16, 6, 4, C['GLV_DRK']) # thumb
    grid[42:46, 20:28] = C['GLV_DEP']

    # Right Glove (centered r=38, c=40)
    # Cuff
    draw_rect(grid, 24, 36, 29, 46, C['CUFF_W'])
    grid[28:30, 36:47] = C['CUFF_S']
    # Main Glove Body
    draw_ellipse(grid, 37, 41, 11, 10, C['GLV_MID'])
    draw_ellipse(grid, 34, 39, 8, 7, C['GLV_BRT'])
    draw_ellipse(grid, 32, 38, 4, 4, C['GLV_LGT'])
    draw_ellipse(grid, 40, 47, 6, 4, C['GLV_DRK'])
    grid[44:48, 36:44] = C['GLV_DEP']

    # Laces criss-cross across cuffs
    for r in range(23, 27):
        grid[r, 25] = C['LACE_W']
        grid[r, 41] = C['LACE_W']

    apply_outline(grid, C['OUT'])
    return grid

# 6. SOCCER GOAL (prod_sports_0006)
def draw_soccer_goal() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'GRASS_L':  hex_to_rgba("#4ADE80"),
        'GRASS_M':  hex_to_rgba("#16A34A"),
        'GRASS_D':  hex_to_rgba("#14532D"),
        'POST_W':   hex_to_rgba("#FFFFFF"),
        'POST_S':   hex_to_rgba("#CBD5E1"),
        'NET_W':    hex_to_rgba("#F1F5F9"),
        'NET_D':    hex_to_rgba("#94A3B8"),
        'BALL_W':   hex_to_rgba("#FFFFFF"),
        'BALL_S':   hex_to_rgba("#E2E8F0"),
        'BALL_BLK': hex_to_rgba("#0F172A"),
        'LINE_W':   hex_to_rgba("#F8FAFC")
    }
    # Green Pitch at bottom (r=44..64, c=0..64)
    draw_rect(grid, 44, 0, 63, 63, C['GRASS_M'])
    grid[54:64, 0:64] = C['GRASS_D']
    grid[44:48, 0:64] = C['GRASS_L']
    # White pitch boundary line
    draw_rect(grid, 50, 0, 52, 63, C['LINE_W'])

    # White Goal Post & Crossbar (left post at c=8..11, crossbar at r=8..11)
    draw_rect(grid, 8, 8, 52, 11, C['POST_W'])
    grid[8:53, 11] = C['POST_S']
    draw_rect(grid, 8, 8, 11, 56, C['POST_W'])
    grid[11, 8:57] = C['POST_S']

    # Diamond Goal Netting in background (r=12..50, c=12..60)
    for r in range(12, 50, 4):
        for c in range(12, 60, 4):
            grid[r, c] = C['NET_W']
            if (r + c) % 8 == 0: grid[r, c] = C['NET_D']

    # Soccer Ball bulging into net at center-right (center r=30, c=38, rad=14)
    draw_ellipse(grid, 30, 38, 14, 14, C['BALL_W'])
    grid[36:44, 32:46] = C['BALL_S']

    # Pentagonal Black Patches on soccer ball
    # Center pentagon
    draw_ellipse(grid, 30, 38, 4, 4, C['BALL_BLK'])
    # Surrounding pentagons
    for dr, dc in [(-8, 0), (7, -7), (7, 7), (-4, -8), (-4, 8)]:
        draw_ellipse(grid, 30 + dr, 38 + dc, 3, 3, C['BALL_BLK'])

    apply_outline(grid, C['OUT'])
    return grid

# 7. BASEBALL & GLOVE (prod_sports_0007)
def draw_baseball_and_glove() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'DIRT_L':   hex_to_rgba("#D97706"),
        'DIRT_D':   hex_to_rgba("#92400E"),
        'BAT_L':    hex_to_rgba("#FDE68A"),
        'BAT_M':    hex_to_rgba("#F59E0B"),
        'BAT_D':    hex_to_rgba("#B45309"),
        'GLV_L':    hex_to_rgba("#B45309"),
        'GLV_M':    hex_to_rgba("#78350F"),
        'GLV_D':    hex_to_rgba("#451A03"),
        'BALL_W':   hex_to_rgba("#FFFFFF"),
        'BALL_S':   hex_to_rgba("#E2E8F0"),
        'SEAM_R':   hex_to_rgba("#DC2626")
    }
    # Infield Clay Dirt at bottom (r=52..64)
    draw_ellipse(grid, 58, 32, 6, 28, C['DIRT_L'])
    grid[56:64, 6:58] = C['DIRT_D']

    # Wooden Baseball Bat lying diagonally from (12, 10) to (54, 52)
    for i in range(46):
        br = int(12 + i * 0.9)
        bc = int(10 + i * 0.9)
        hw = int(1 + (i / 46.0) * 3)
        draw_rect(grid, br - hw, bc - hw, br + hw, bc + hw, C['BAT_M'])
        grid[br - hw, bc - hw] = C['BAT_L']
        grid[br + hw, bc + hw] = C['BAT_D']

    # Leather Baseball Mitt / Glove (centered r=36, c=28, rad=14)
    draw_ellipse(grid, 36, 28, 14, 15, C['GLV_M'])
    draw_ellipse(grid, 34, 28, 10, 11, C['GLV_L'])
    grid[42:50, 20:36] = C['GLV_D']

    # Glove fingers & web pocket
    draw_ellipse(grid, 26, 20, 5, 4, C['GLV_M']) # thumb
    draw_ellipse(grid, 22, 28, 5, 4, C['GLV_M']) # finger

    # White Baseball nestled in pocket (center r=30, c=34, rad=8)
    draw_ellipse(grid, 30, 34, 8, 8, C['BALL_W'])
    grid[32:38, 32:41] = C['BALL_S']

    # Red Curved Seam Stitches on baseball
    for deg in range(-50, 70, 20):
        rad = np.radians(deg)
        sr = int(30 + np.sin(rad) * 6)
        sc = int(34 + np.cos(rad) * 6)
        grid[sr, sc] = C['SEAM_R']

    apply_outline(grid, C['OUT'])
    return grid

# 8. TENNIS RACKET (prod_sports_0008)
def draw_tennis_racket() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C1A30"),
        'COURT_B':  hex_to_rgba("#1D4ED8"),
        'COURT_D':  hex_to_rgba("#1E3A8A"),
        'LINE_W':   hex_to_rgba("#FFFFFF"),
        'FRAME_CY': hex_to_rgba("#06B6D4"),
        'FRAME_D':  hex_to_rgba("#0891B2"),
        'STRINGS':  hex_to_rgba("#F8FAFC"),
        'GRIP_BLK': hex_to_rgba("#0F172A"),
        'GRIP_W':   hex_to_rgba("#CBD5E1"),
        'BALL_OPT': hex_to_rgba("#A3E635"),
        'BALL_D':   hex_to_rgba("#65A30D"),
        'SEAM_W':   hex_to_rgba("#FFFFFF")
    }
    # Blue Tennis Court background (r=0..64)
    for r in range(64):
        grid[r, :] = C['COURT_B'] if r < 40 else C['COURT_D']
    # White Court Baseline
    draw_rect(grid, 48, 0, 50, 63, C['LINE_W'])

    # Tennis Racket Shaft & Grip (angled from (32, 28) down to (58, 12))
    for i in range(28):
        gr = int(32 + i * 0.95)
        gc = int(28 - i * 0.55)
        draw_rect(grid, gr, gc - 2, gr + 1, gc + 2, C['FRAME_CY'])
        if i > 12:
            grid[gr, gc - 2:gc + 3] = C['GRIP_BLK'] if (gr + gc) % 3 != 0 else C['GRIP_W']

    # Oval Tennis Racket Head Frame (center r=22, c=38, rad_r=15, rad_c=12)
    cr, cc = 22, 38
    for r in range(cr - 15, cr + 16):
        for c in range(cc - 13, cc + 14):
            dr, dc = (r - cr) / 15.0, (c - cc) / 12.0
            dist_sq = dr*dr + dc*dc
            if 0.70 <= dist_sq <= 1.0:
                grid[r, c] = C['FRAME_CY']
                if c > cc: grid[r, c] = C['FRAME_D']
            elif dist_sq < 0.70:
                # String cross-hatching
                if r % 3 == 0 or c % 3 == 0:
                    grid[r, c] = C['STRINGS']

    # Fuzzy Optic Yellow Tennis Ball (center r=36, c=48, rad=7)
    draw_ellipse(grid, 36, 48, 7, 7, C['BALL_OPT'])
    grid[38:43, 46:53] = C['BALL_D']
    # White S-curved seam on tennis ball
    for deg in range(-60, 60, 20):
        rad = np.radians(deg)
        br = int(36 + np.sin(rad) * 5)
        bc = int(48 + np.cos(rad) * 5)
        grid[br, bc] = C['SEAM_W']

    apply_outline(grid, C['OUT'])
    return grid

# 9. BOWLING STRIKE (prod_sports_0009)
def draw_bowling_strike() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'LANE_L':   hex_to_rgba("#FDE68A"),
        'LANE_M':   hex_to_rgba("#F59E0B"),
        'LANE_D':   hex_to_rgba("#B45309"),
        'GUTTER':   hex_to_rgba("#1E293B"),
        'PIN_W':    hex_to_rgba("#FFFFFF"),
        'PIN_S':    hex_to_rgba("#E2E8F0"),
        'PIN_RED':  hex_to_rgba("#DC2626"),
        'BALL_BLK': hex_to_rgba("#0F172A"),
        'BALL_L':   hex_to_rgba("#334155"),
        'HOLE_W':   hex_to_rgba("#CBD5E1"),
        'SPARK':    hex_to_rgba("#FACC15")
    }
    # Wooden Bowling Lane Planks (r=24..64, c=8..56)
    draw_rect(grid, 24, 8, 63, 56, C['LANE_M'])
    for c in range(8, 57, 4):
        grid[24:64, c] = C['LANE_D']
    grid[48:64, 12:52] = C['LANE_L']

    # Dark Gutters on sides
    draw_rect(grid, 24, 0, 63, 7, C['GUTTER'])
    draw_rect(grid, 24, 57, 63, 63, C['GUTTER'])

    # White Bowling Pins flying apart in strike impact (r=8..32)
    # Pin 1 (flying top-left: r=10..22, c=14..20)
    draw_ellipse(grid, 16, 17, 6, 3, C['PIN_W'])
    grid[13:15, 15:19] = C['PIN_RED']

    # Pin 2 (flying top-right: r=10..22, c=44..50)
    draw_ellipse(grid, 16, 47, 6, 3, C['PIN_W'])
    grid[13:15, 45:49] = C['PIN_RED']

    # Pin 3 (falling center: r=18..30, c=30..36)
    draw_ellipse(grid, 24, 33, 6, 3, C['PIN_W'])
    grid[21:23, 31:35] = C['PIN_RED']

    # Pin 4 (flying left: r=22..34, c=20..26)
    draw_ellipse(grid, 28, 23, 6, 3, C['PIN_W'])
    grid[25:27, 21:25] = C['PIN_RED']

    # Impact Sparks radiating from collision point (r=20..26, c=28..38)
    for sr, sc in [(20, 28), (18, 36), (24, 40), (22, 24)]:
        draw_ellipse(grid, sr, sc, 1, 1, C['SPARK'])

    # Glossy Black Bowling Ball (center r=42, c=34, rad=11)
    draw_ellipse(grid, 42, 34, 11, 11, C['BALL_BLK'])
    draw_ellipse(grid, 40, 32, 6, 6, C['BALL_L'])

    # 3 Finger Holes
    draw_ellipse(grid, 37, 30, 2, 2, C['HOLE_W'])
    draw_ellipse(grid, 35, 34, 2, 2, C['HOLE_W'])
    draw_ellipse(grid, 40, 35, 2, 2, C['HOLE_W'])

    apply_outline(grid, C['OUT'])
    return grid

# 10. TROPHY CUP (prod_sports_0010)
def draw_trophy_cup() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'GOLD_BR':  hex_to_rgba("#FEF08A"),
        'GOLD_L':   hex_to_rgba("#FACC15"),
        'GOLD_M':   hex_to_rgba("#EAB308"),
        'GOLD_D':   hex_to_rgba("#CA8A04"),
        'GOLD_DK':  hex_to_rgba("#854D0E"),
        'WOOD_M':   hex_to_rgba("#582910"),
        'WOOD_D':   hex_to_rgba("#381708"),
        'PLATE_G':  hex_to_rgba("#FEF08A"),
        'RIBBON_B': hex_to_rgba("#2563EB"),
        'RIBBON_L': hex_to_rgba("#60A5FA"),
        'STAR':     hex_to_rgba("#FFFFFF")
    }
    # Heavy Wooden Mahogany Pedestal Base (r=48..60, c=16..48)
    draw_rect(grid, 48, 18, 60, 46, C['WOOD_M'])
    grid[54:61, 18:47] = C['WOOD_D']
    grid[48, 18:47] = C['WOOD_M']

    # Golden Engraved Nameplate on Base (r=51..57, c=24..40)
    draw_rect(grid, 51, 24, 57, 40, C['PLATE_G'])
    grid[53:56, 26:38] = C['WOOD_D'] # inscription lines

    # Trophy Stem / Fluted Column (r=40..48, c=28..36)
    draw_rect(grid, 40, 28, 48, 36, C['GOLD_M'])
    draw_ellipse(grid, 47, 32, 2, 6, C['GOLD_L'])
    draw_ellipse(grid, 41, 32, 2, 5, C['GOLD_BR'])

    # Chalice / Cup Body (bell shaped: r=14..40, c=18..46)
    for r in range(14, 41):
        t = (r - 14) / 26.0
        hw = int(14 - t * 8)
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['GOLD_M'])
        grid[r, 32 - hw:32] = C['GOLD_L']
        grid[r, 32:32 + hw + 1] = C['GOLD_D']
        if abs(32 - hw) > 2:
            grid[r, 32 - hw + 2] = C['GOLD_BR']

    # Cup Rim (r=12..16, c=16..48)
    draw_ellipse(grid, 14, 32, 3, 15, C['GOLD_L'])
    grid[13, 18:46] = C['GOLD_BR']

    # Dual Classical Curved Side Handles (r=16..36, Left c=8..18, Right c=46..56)
    # Left handle
    draw_ellipse(grid, 25, 14, 9, 6, C['GOLD_L'])
    draw_ellipse(grid, 25, 15, 6, 4, C['OUT'])
    # Right handle
    draw_ellipse(grid, 25, 50, 9, 6, C['GOLD_D'])
    draw_ellipse(grid, 25, 49, 6, 4, C['OUT'])

    # Blue 1st Place Ribbon draped from left handle (r=28..46, c=10..18)
    draw_rect(grid, 30, 11, 46, 17, C['RIBBON_B'])
    grid[30:47, 13:15] = C['RIBBON_L']
    # V-cut ribbon tail
    draw_ellipse(grid, 46, 14, 2, 3, C['OUT'])

    # Victory Sparkle Stars in background
    for sr, sc in [(8, 12), (6, 52), (18, 6), (16, 58)]:
        grid[sr, sc] = C['STAR']

    apply_outline(grid, C['OUT'])
    return grid

SPORTS_ARTWORKS = [
    ("prod_sports_0001", "Retro Skateboard",    "sports", draw_retro_skateboard),
    ("prod_sports_0002", "Retro Roller Skate",  "sports", draw_retro_roller_skate),
    ("prod_sports_0003", "Basketball Hoop",     "sports", draw_basketball_hoop),
    ("prod_sports_0004", "Surfboard Wave",      "sports", draw_surfboard_wave),
    ("prod_sports_0005", "Boxing Gloves",       "sports", draw_boxing_gloves),
    ("prod_sports_0006", "Soccer Goal",         "sports", draw_soccer_goal),
    ("prod_sports_0007", "Baseball & Glove",    "sports", draw_baseball_and_glove),
    ("prod_sports_0008", "Tennis Racket",       "sports", draw_tennis_racket),
    ("prod_sports_0009", "Bowling Strike",      "sports", draw_bowling_strike),
    ("prod_sports_0010", "Trophy Cup",          "sports", draw_trophy_cup),
]
