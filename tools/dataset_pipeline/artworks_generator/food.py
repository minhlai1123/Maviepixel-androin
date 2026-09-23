"""
Food category artwork generators (prod_food_0001 to prod_food_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. DELICIOUS RAMEN (prod_food_0001)
def draw_delicious_ramen() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#181418"),
        'BOWL_BL': hex_to_rgba("#1E40AF"),
        'BOWL_DK': hex_to_rgba("#172554"),
        'BOWL_W':  hex_to_rgba("#F8FAFC"),
        'BOWL_S':  hex_to_rgba("#CBD5E1"),
        'BROTH_L': hex_to_rgba("#D97706"),
        'BROTH_D': hex_to_rgba("#92400E"),
        'NOODLE':  hex_to_rgba("#FDE047"),
        'NOODLE_S':hex_to_rgba("#CA8A04"),
        'EGG_WHT': hex_to_rgba("#FFFFFF"),
        'EGG_YLK': hex_to_rgba("#EA580C"),
        'PORK_M':  hex_to_rgba("#C2410C"),
        'PORK_F':  hex_to_rgba("#FDBA74"),
        'SCALL':   hex_to_rgba("#22C55E"),
        'NARUTO_P':hex_to_rgba("#F43F5E")
    }
    for r in range(24, 56):
        for c in range(8, 56):
            dr = (r - 36) / 18.0
            dc = (c - 32) / 24.0
            if r >= 36 and dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['BOWL_DK'] if (dr > 0.6 or dc > 0.6) else C['BOWL_BL']
            elif r < 36 and ((r - 36)/10.0)**2 + dc*dc <= 1.0:
                grid[r, c] = C['BOWL_BL']

    draw_rect(grid, 53, 22, 56, 42, C['BOWL_DK'])

    for r in range(26, 44):
        for c in range(11, 53):
            dr = (r - 34) / 8.5
            dc = (c - 32) / 21.0
            if dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['BROTH_D'] if dr > 0.3 else C['BROTH_L']

    for r in range(18, 34):
        for c in range(13, 22):
            grid[r, c] = C['BOWL_DK'] if (c == 17 or r == 22) else C['OUT']

    for r in range(30, 42):
        for c in range(20, 48):
            if grid[r, c, 3] > 0 and grid[r, c, 0] in [C['BROTH_L'][0], C['BROTH_D'][0]]:
                grid[r, c] = C['NOODLE'] if (r + (c // 2)) % 3 == 0 else C['NOODLE_S']

    for r in range(28, 38):
        for c in range(34, 46):
            dr = (r - 33) / 4.5
            dc = (c - 40) / 5.5
            if dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['PORK_F'] if dr*dr + dc*dc <= 0.4 else C['PORK_M']

    for r in range(32, 41):
        for c in range(21, 31):
            dr = (r - 36) / 4.0
            dc = (c - 26) / 4.5
            if dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['EGG_YLK'] if dr*dr + dc*dc <= 0.4 else C['EGG_WHT']

    for r in range(27, 34):
        for c in range(25, 33):
            dr = (r - 30) / 3.0
            dc = (c - 29) / 3.5
            if dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['NARUTO_P'] if abs(dr*dr + dc*dc - 0.4) <= 0.2 else C['BOWL_W']

    for r, c in [(38, 31), (39, 32), (37, 33), (40, 34), (39, 36), (38, 38), (41, 37)]:
        grid[r, c:c+2] = C['SCALL']

    for r, c in [(14, 28), (15, 29), (16, 29), (18, 28), (20, 27), (12, 36), (14, 37), (16, 37), (18, 38), (20, 39)]:
        grid[r, c] = C['BOWL_S']

    for c in range(9, 55):
        if grid[35, c, 3] > 0 and grid[35, c, 0] == C['BOWL_BL'][0] and c % 3 == 0:
            grid[35, c] = C['BOWL_W']

    apply_outline(grid, C['OUT'])
    return grid

# 2. PEPPERONI PIZZA (prod_food_0002)
def draw_pepperoni_pizza() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1F1300"),
        'CRUST_L':  hex_to_rgba("#FDE68A"),
        'CRUST_M':  hex_to_rgba("#D97706"),
        'CRUST_D':  hex_to_rgba("#92400E"),
        'CHEESE_L': hex_to_rgba("#FEF08A"),
        'CHEESE_M': hex_to_rgba("#FBBF24"),
        'CHEESE_D': hex_to_rgba("#F59E0B"),
        'SAUCE':    hex_to_rgba("#DC2626"),
        'PEPPERONI':hex_to_rgba("#B91C1C"),
        'PEP_SHD':  hex_to_rgba("#7F1D1D"),
        'BASIL':    hex_to_rgba("#15803D"),
        'STRETCH':  hex_to_rgba("#FFFBEB")
    }
    # Pizza slice triangle pointing to bottom-left (52, 14), crust on top-right (14..22, 28..54)
    # Crust arc at top
    for r in range(12, 22):
        for c in range(24, 56):
            if (r - 22)**2 + (c - 40)**2 / 4.0 <= 36:
                grid[r, c] = C['CRUST_L'] if r <= 15 else C['CRUST_M']
                if r >= 19: grid[r, c] = C['CRUST_D']

    # Triangular Cheese body
    p1 = (18, 26)
    p2 = (22, 54)
    tip = (54, 14)
    for r in range(18, 55):
        t = (r - 18) / 36.0
        c_left = int(p1[1] * (1 - t) + tip[1] * t)
        c_right = int(p2[1] * (1 - t) + tip[1] * t)
        for c in range(c_left, c_right + 1):
            grid[r, c] = C['CHEESE_L'] if (r + c) % 2 == 0 else C['CHEESE_M']
            if c == c_left or c == c_right: grid[r, c] = C['SAUCE']

    # Round Pepperoni Slices (centers at (26, 36), (32, 26), (36, 42), (44, 24))
    for pr, pc in [(26, 36), (32, 28), (36, 40), (44, 22)]:
        draw_ellipse(grid, pr, pc, 4, 4, C['PEPPERONI'])
        grid[pr, pc] = C['PEP_SHD']
        grid[pr-1, pc-1] = C['CHEESE_L'] # oil shine

    # Basil specks
    for br, bc in [(28, 30), (34, 34), (40, 30), (48, 18), (38, 46)]:
        grid[br, bc:bc+2] = C['BASIL']

    # Melted cheese drip at tip
    grid[55, 13:16] = C['STRETCH']
    grid[56, 14] = C['STRETCH']

    apply_outline(grid, C['OUT'])
    return grid

# 3. SUSHI PLATTER (prod_food_0003)
def draw_sushi_platter() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'SLATE_L':  hex_to_rgba("#475569"),
        'SLATE_M':  hex_to_rgba("#334155"),
        'SLATE_D':  hex_to_rgba("#1E293B"),
        'RICE_W':   hex_to_rgba("#FFFFFF"),
        'RICE_S':   hex_to_rgba("#E2E8F0"),
        'SALMON_L': hex_to_rgba("#FB923C"),
        'SALMON_M': hex_to_rgba("#F97316"),
        'SALMON_D': hex_to_rgba("#EA580C"),
        'NORI':     hex_to_rgba("#064E3B"),
        'TUNA_RED': hex_to_rgba("#BE123C"),
        'WASABI':   hex_to_rgba("#84CC16"),
        'GINGER':   hex_to_rgba("#F472B6"),
        'WOOD_CHOP':hex_to_rgba("#B45309")
    }
    # Dark slate platter (isometric perspective r=20..52, c=8..56)
    draw_ellipse(grid, 36, 32, 14, 24, C['SLATE_M'])
    draw_ellipse(grid, 35, 32, 12, 22, C['SLATE_L'])
    draw_rect(grid, 46, 12, 48, 52, C['SLATE_D'])

    # Salmon Nigiri on left (r=28..36, c=16..30)
    # Rice oval
    draw_ellipse(grid, 34, 23, 4, 7, C['RICE_W'])
    grid[35, 18:28] = C['RICE_S']
    # Glossy Salmon drape
    draw_ellipse(grid, 31, 23, 4, 8, C['SALMON_M'])
    for r in range(28, 34):
        grid[r, 19 + (r - 28)] = C['SALMON_L']
        grid[r, 25 + (r - 28)] = C['SALMON_L']

    # Tuna Maki Roll in middle (r=26..38, c=32..44)
    draw_ellipse(grid, 32, 38, 6, 6, C['NORI'])
    draw_ellipse(grid, 32, 38, 4, 4, C['RICE_W'])
    draw_ellipse(grid, 32, 38, 2, 2, C['TUNA_RED'])

    # Bright green Wasabi dollop at top right (r=24..28, c=46..50)
    draw_ellipse(grid, 26, 48, 3, 3, C['WASABI'])

    # Pickled Pink Ginger curls (r=36..40, c=46..52)
    draw_ellipse(grid, 38, 48, 3, 4, C['GINGER'])

    # Pair of wooden chopsticks resting at bottom (r=48..52, c=14..50)
    draw_rect(grid, 49, 14, 50, 48, C['WOOD_CHOP'])
    draw_rect(grid, 52, 16, 53, 50, C['WOOD_CHOP'])

    apply_outline(grid, C['OUT'])
    return grid

# 4. SWEET CUPCAKE (prod_food_0004)
def draw_sweet_cupcake() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#2A0812"),
        'PLATE':    hex_to_rgba("#F1F5F9"),
        'PLATE_S':  hex_to_rgba("#CBD5E1"),
        'WAFER':    hex_to_rgba("#D97706"),
        'WAFER_S':  hex_to_rgba("#78350F"),
        'CHERRY':   hex_to_rgba("#DC2626"),
        'FROST_L':  hex_to_rgba("#FCE7F3"),
        'FROST_M':  hex_to_rgba("#F472B6"),
        'CAKE_L':   hex_to_rgba("#FDE68A"),
        'LINER_L':  hex_to_rgba("#A7F3D0"),
        'LINER_M':  hex_to_rgba("#34D399"),
        'BERRY':    hex_to_rgba("#4338CA"),
        'FORK':     hex_to_rgba("#E2E8F0"),
        'GOLD':     hex_to_rgba("#FACC15")
    }
    # Porcelain plate at bottom (r=52..60, c=8..56)
    draw_ellipse(grid, 56, 32, 5, 24, C['PLATE'])
    grid[56:61, 10:55] = C['PLATE_S']
    
    # Strawberries/blueberries on left plate
    draw_ellipse(grid, 53, 14, 3, 3, C['CHERRY'])
    draw_ellipse(grid, 54, 20, 2, 2, C['BERRY'])
    
    # Golden dessert fork on right plate (r=50..58, c=46..56)
    draw_rect(grid, 54, 46, 55, 56, C['GOLD'])
    grid[52:57, 46:48] = C['FORK']

    # Cupcake liner cup (r=36..54, c=22..42)
    for r in range(36, 54):
        t = (r - 36) / 18.0
        hw = int(11 - t * 2)
        for c in range(32 - hw, 32 + hw + 1):
            grid[r, c] = C['LINER_L'] if c % 3 == 0 else C['LINER_M']

    # Sponge Cake (r=32..36, c=20..44)
    draw_ellipse(grid, 34, 32, 4, 12, C['CAKE_L'])

    # Frosting swirls (r=18..34, c=20..44)
    draw_ellipse(grid, 30, 32, 6, 12, C['FROST_M'])
    draw_ellipse(grid, 28, 32, 5, 11, C['FROST_L'])
    draw_ellipse(grid, 22, 32, 5, 8, C['FROST_M'])
    draw_ellipse(grid, 20, 32, 4, 7, C['FROST_L'])

    # Diagonal wafer roll sticking out to top-left (from r=24, c=28 up to r=8, c=14)
    for i in range(16):
        rr = 24 - i
        cc = 28 - i
        draw_rect(grid, rr, cc, rr+1, cc+2, C['WAFER'] if i % 3 != 0 else C['WAFER_S'])

    # Cherry on top (r=14, c=34)
    draw_ellipse(grid, 14, 34, 4, 4, C['CHERRY'])

    apply_outline(grid, C['OUT'])
    return grid

# 5. STACKED PANCAKES (prod_food_0005)
def draw_stacked_pancakes() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1F1300"),
        'PLATE_W':  hex_to_rgba("#F8FAFC"),
        'PLATE_S':  hex_to_rgba("#CBD5E1"),
        'PAN_L':    hex_to_rgba("#FEF08A"),
        'PAN_M':    hex_to_rgba("#FBBF24"),
        'PAN_D':    hex_to_rgba("#D97706"),
        'SYRUP_L':  hex_to_rgba("#EA580C"),
        'SYRUP_D':  hex_to_rgba("#9A3412"),
        'BUTTER_L': hex_to_rgba("#FEF9C3"),
        'BUTTER_M': hex_to_rgba("#FDE047"),
        'BLUEBERRY':hex_to_rgba("#1E1B4B"),
        'BERRY_L':  hex_to_rgba("#312E81"),
        'BERRY_W':  hex_to_rgba("#818CF8")
    }
    # White ceramic plate (r=46..58, c=6..58)
    draw_ellipse(grid, 52, 32, 6, 26, C['PLATE_W'])
    grid[54:57, 10:54] = C['PLATE_S']

    # 3 Stacked Fluffy Pancakes
    # Pancake 1 (bottom: r=42..48, c=12..52)
    draw_ellipse(grid, 45, 32, 5, 20, C['PAN_M'])
    draw_ellipse(grid, 43, 32, 4, 19, C['PAN_L'])
    grid[46:49, 14:50] = C['PAN_D']

    # Pancake 2 (middle: r=34..42, c=14..50)
    draw_ellipse(grid, 38, 32, 5, 18, C['PAN_M'])
    draw_ellipse(grid, 36, 32, 4, 17, C['PAN_L'])
    grid[39:42, 16:48] = C['PAN_D']

    # Pancake 3 (top: r=26..34, c=16..48)
    draw_ellipse(grid, 30, 32, 5, 16, C['PAN_M'])
    draw_ellipse(grid, 28, 32, 4, 15, C['PAN_L'])
    grid[31:34, 18:46] = C['PAN_D']

    # Dripping Maple Syrup running down sides
    syrup_drips = [(28, 24, 14), (29, 36, 12), (30, 42, 8)]
    for dr, dc, h in syrup_drips:
        for step in range(h):
            grid[dr + step, dc] = C['SYRUP_L']
            grid[dr + step, dc+1] = C['SYRUP_D']

    # Melting Butter Cube on top (centered r=23, c=32, 6x6)
    draw_rect(grid, 20, 29, 25, 35, C['BUTTER_M'])
    draw_rect(grid, 20, 29, 22, 35, C['BUTTER_L'])

    # Fresh Blueberries scattered on stack
    for br, bc in [(26, 22), (28, 40), (46, 16)]:
        draw_ellipse(grid, br, bc, 3, 3, C['BLUEBERRY'])
        grid[br-1, bc] = C['BERRY_W']

    apply_outline(grid, C['OUT'])
    return grid

# 6. GLAZED DONUT (prod_food_0006)
def draw_glazed_donut() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0612"),
        'NAPKIN':   hex_to_rgba("#F1F5F9"),
        'NAP_CHK':  hex_to_rgba("#E2E8F0"),
        'DOUGH_L':  hex_to_rgba("#FDE68A"),
        'DOUGH_M':  hex_to_rgba("#D97706"),
        'DOUGH_D':  hex_to_rgba("#92400E"),
        'GLAZE_L':  hex_to_rgba("#FCE7F3"),
        'GLAZE_M':  hex_to_rgba("#F472B6"),
        'GLAZE_D':  hex_to_rgba("#DB2777"),
        'SPRNK_CY': hex_to_rgba("#38BDF8"),
        'SPRNK_YL': hex_to_rgba("#FACC15"),
        'SPRNK_W':  hex_to_rgba("#FFFFFF"),
        'SPRNK_GR': hex_to_rgba("#4ADE80")
    }
    # Checkered Paper Napkin at bottom (r=48..60, c=8..56)
    draw_ellipse(grid, 54, 32, 6, 24, C['NAPKIN'])
    for r in range(48, 61):
        for c in range(12, 53):
            if (r // 3 + c // 3) % 2 == 0:
                grid[r, c] = C['NAP_CHK']

    # Golden Fried Dough Torus (center r=32, c=32, outer rad=19, hole rad=7)
    cr, cc = 32, 32
    for r in range(cr - 19, cr + 20):
        for c in range(cc - 20, cc + 21):
            dr, dc = (r - cr) / 18.0, (c - cc) / 19.0
            dist_sq = dr*dr + dc*dc
            if 0.16 <= dist_sq <= 1.0:
                grid[r, c] = C['DOUGH_M']
                if r >= 40 or dist_sq > 0.8: grid[r, c] = C['DOUGH_D']
                elif r <= 24: grid[r, c] = C['DOUGH_L']

    # Wavy Strawberry Pink Icing Glaze (coating upper half and dripping down)
    for r in range(cr - 18, cr + 17):
        for c in range(cc - 19, cc + 20):
            dr, dc = (r - cr) / 17.0, (c - cc) / 18.0
            dist_sq = dr*dr + dc*dc
            drip_wav = np.sin(c * 0.8) * 0.1
            if 0.18 <= dist_sq <= (0.85 + drip_wav):
                grid[r, c] = C['GLAZE_M']
                if r <= 24: grid[r, c] = C['GLAZE_L']
                elif r >= 36 or dist_sq > 0.75: grid[r, c] = C['GLAZE_D']

    # Multi-colored Sprinkles
    sprinkles = [
        (20, 22, C['SPRNK_CY']), (18, 38, C['SPRNK_YL']), (24, 16, C['SPRNK_W']),
        (22, 44, C['SPRNK_GR']), (34, 15, C['SPRNK_YL']), (36, 48, C['SPRNK_CY']),
        (40, 24, C['SPRNK_W']), (40, 40, C['SPRNK_GR']), (28, 45, C['SPRNK_YL']),
        (16, 28, C['SPRNK_CY']), (26, 20, C['SPRNK_GR']), (38, 32, C['SPRNK_W'])
    ]
    for sr, sc, col in sprinkles:
        draw_rect(grid, sr, sc, sr, sc + 1, col)

    apply_outline(grid, C['OUT'])
    return grid

# 7. JUICY BURGER (prod_food_0007)
def draw_juicy_burger() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'BOARD_L':  hex_to_rgba("#B45309"),
        'BOARD_D':  hex_to_rgba("#78350F"),
        'BUN_L':    hex_to_rgba("#FDE68A"),
        'BUN_M':    hex_to_rgba("#D97706"),
        'BUN_D':    hex_to_rgba("#92400E"),
        'SESAME':   hex_to_rgba("#FFFFFF"),
        'PATTY_M':  hex_to_rgba("#451A03"),
        'PATTY_D':  hex_to_rgba("#270F02"),
        'CHEESE':   hex_to_rgba("#FACC15"),
        'TOMATO':   hex_to_rgba("#DC2626"),
        'LETTUCE':  hex_to_rgba("#22C55E"),
        'PICKLE':   hex_to_rgba("#15803D"),
        'FRY_BOX':  hex_to_rgba("#DC2626"),
        'FRY_L':    hex_to_rgba("#EF4444")
    }
    # Wooden Serving Board at bottom (r=54..62, c=4..60)
    draw_ellipse(grid, 58, 32, 4, 28, C['BOARD_L'])
    grid[57:62, 6:59] = C['BOARD_D']

    # Crispy Golden French Fries Carton on left (r=36..56, c=4..16)
    draw_rect(grid, 38, 4, 56, 14, C['FRY_BOX'])
    grid[38, 4:15] = C['FRY_L']
    # Fries sticks sticking out top
    for c in [5, 7, 9, 11, 13]:
        h = 10 + (c % 3) * 4
        draw_rect(grid, 38 - h, c, 38, c + 1, C['CHEESE'])
        grid[38 - h, c] = C['BOARD_L']

    # Bottom Toasted Bun (r=48..55, c=16..52)
    draw_ellipse(grid, 51, 34, 4, 18, C['BUN_M'])
    grid[52:56, 16:53] = C['BUN_D']

    # Grilled Beef Patty (r=42..49, c=14..54)
    draw_ellipse(grid, 45, 34, 4, 20, C['PATTY_M'])
    grid[45:49, 14:55] = C['PATTY_D']

    # Melted Cheddar Cheese Layer with dripping corners (r=38..44, c=14..54)
    draw_rect(grid, 39, 16, 42, 52, C['CHEESE'])
    # Cheese drips hanging over patty
    grid[42:47, 22:25] = C['CHEESE']
    grid[42:46, 44:47] = C['CHEESE']

    # Red Tomato Slices (r=35..40, c=16..52)
    draw_rect(grid, 36, 18, 39, 50, C['TOMATO'])

    # Ruffled Crisp Green Lettuce (r=32..37, c=12..56)
    for c in range(14, 55):
        h = int(np.sin(c * 0.8) * 2)
        grid[33 + h:36 + h, c] = C['LETTUCE']
        if c % 3 == 0: grid[32 + h, c] = C['PICKLE']

    # Top Brioche Bun Crown (domed r=14..33, c=14..54)
    draw_ellipse(grid, 25, 34, 11, 20, C['BUN_M'])
    draw_ellipse(grid, 22, 34, 7, 16, C['BUN_L'])
    grid[28:34, 14:55] = C['BUN_D']

    # White Sesame Seeds sprinkled on bun
    sesame_seeds = [
        (18, 28), (16, 36), (20, 42), (22, 22), (22, 34), (24, 46), (26, 30), (26, 38)
    ]
    for sr, sc in sesame_seeds:
        draw_rect(grid, sr, sc, sr, sc + 1, C['SESAME'])

    apply_outline(grid, C['OUT'])
    return grid

# 8. TACO SUPREME (prod_food_0008)
def draw_taco_supreme() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'PLATE_W':  hex_to_rgba("#F1F5F9"),
        'PLATE_S':  hex_to_rgba("#CBD5E1"),
        'SHELL_L':  hex_to_rgba("#FEF08A"),
        'SHELL_M':  hex_to_rgba("#FACC15"),
        'SHELL_D':  hex_to_rgba("#D97706"),
        'BEEF':     hex_to_rgba("#451A03"),
        'LETTUCE':  hex_to_rgba("#22C55E"),
        'CHEESE':   hex_to_rgba("#F97316"),
        'TOMATO':   hex_to_rgba("#DC2626"),
        'CREAM':    hex_to_rgba("#FFFFFF"),
        'LIME_GRN': hex_to_rgba("#84CC16"),
        'LIME_LGT': hex_to_rgba("#BEF264")
    }
    # Oval Serving Plate (r=50..60, c=6..58)
    draw_ellipse(grid, 55, 32, 5, 26, C['PLATE_W'])
    grid[55:60, 8:57] = C['PLATE_S']

    # Fresh Lime Wedge on left plate (r=48..56, c=10..22)
    draw_ellipse(grid, 52, 16, 4, 6, C['LIME_GRN'])
    draw_ellipse(grid, 52, 16, 2, 4, C['LIME_LGT'])

    # Folded Crispy Corn Taco Shell (r=20..52, c=18..54)
    # Outer golden curved shell
    for r in range(24, 52):
        t = (r - 24) / 28.0
        w = int(t * 16)
        draw_rect(grid, r, 36 - w, r, 36 + w, C['SHELL_M'])
        grid[r, 36 - w] = C['SHELL_D']
        grid[r, 36 + w] = C['SHELL_L']

    # Dark Seasoned Beef Filling in taco mouth (r=26..38, c=24..48)
    draw_ellipse(grid, 32, 36, 6, 12, C['BEEF'])

    # Shredded Crisp Lettuce (r=20..32, c=22..50)
    for c in range(22, 50):
        h = int(np.sin(c * 1.1) * 3)
        grid[24 + h:28 + h, c] = C['LETTUCE']

    # Diced Red Tomatoes & Cheddar Cheese shreds
    for tr, tc in [(24, 26), (22, 34), (26, 42), (24, 46)]:
        draw_ellipse(grid, tr, tc, 2, 2, C['TOMATO'])
    for cr, cc in [(22, 28), (26, 32), (20, 38), (24, 40)]:
        grid[cr, cc:cc + 2] = C['CHEESE']

    # Swirl of White Sour Cream on top (r=18..24, c=30..38)
    draw_ellipse(grid, 20, 34, 3, 5, C['CREAM'])

    apply_outline(grid, C['OUT'])
    return grid

# 9. ICE CREAM SUNDAE (prod_food_0009)
def draw_ice_cream_sundae() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0612"),
        'GLASS_W':  hex_to_rgba("#FFFFFF"),
        'GLASS_CY': hex_to_rgba("#E0F2FE"),
        'GLASS_SH': hex_to_rgba("#BAE6FD"),
        'VANILLA':  hex_to_rgba("#FEF9C3"),
        'CHOC_M':   hex_to_rgba("#582910"),
        'CHOC_D':   hex_to_rgba("#381708"),
        'WHIP_W':   hex_to_rgba("#FFFFFF"),
        'WHIP_SH':  hex_to_rgba("#F1F5F9"),
        'CHERRY':   hex_to_rgba("#DC2626"),
        'CHERRY_D': hex_to_rgba("#881337"),
        'STEM':     hex_to_rgba("#15803D"),
        'WAFER':    hex_to_rgba("#D97706"),
        'SPRNK_PK': hex_to_rgba("#F472B6")
    }
    # Tulip Glass Sundae Dish: Base, Stem, Bowl (r=36..60, c=16..48)
    # Glass pedestal base (r=56..60, c=22..42)
    draw_ellipse(grid, 58, 32, 3, 10, C['GLASS_SH'])
    grid[57, 24:41] = C['GLASS_W']
    # Slender glass stem (r=48..56, c=30..34)
    draw_rect(grid, 48, 30, 56, 34, C['GLASS_SH'])
    grid[48:57, 31] = C['GLASS_W']
    # Tulip flare bowl (r=36..48, c=18..46)
    for r in range(36, 49):
        t = (r - 36) / 12.0
        hw = int(14 - t * 8)
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['GLASS_CY'])
        grid[r, 32 + hw] = C['GLASS_SH']
        grid[r, 32 - hw] = C['GLASS_W']

    # Two Ice Cream Scoops: Chocolate scoop at left, Vanilla at right
    # Chocolate Scoop (r=24..38, c=16..34)
    draw_ellipse(grid, 30, 25, 7, 8, C['CHOC_M'])
    grid[31:37, 18:27] = C['CHOC_D']
    # Vanilla Scoop (r=24..38, c=30..48)
    draw_ellipse(grid, 30, 38, 7, 8, C['VANILLA'])

    # Hot Fudge Drips dripping down scoops
    for dr, dc, h in [(24, 28, 10), (26, 36, 8), (28, 22, 6)]:
        for step in range(h):
            grid[dr + step, dc] = C['CHOC_D']

    # Swirling Cloud of Whipped Cream on top (r=14..26, c=24..40)
    draw_ellipse(grid, 20, 32, 6, 8, C['WHIP_W'])
    draw_ellipse(grid, 18, 32, 4, 5, C['WHIP_SH'])
    # Pink sprinkles on whipped cream
    grid[18, 28] = C['SPRNK_PK']
    grid[22, 36] = C['SPRNK_PK']

    # Wafer fan / Pirouline stick angled to top-left (from (24, 26) to (8, 14))
    for i in range(16):
        grid[24 - i, 26 - int(i * 0.75)] = C['WAFER']
        grid[24 - i, 27 - int(i * 0.75)] = C['CHOC_M']

    # Red Cherry on Top of sundae (centered r=12, c=33, rad=4)
    draw_ellipse(grid, 12, 33, 4, 4, C['CHERRY'])
    grid[14, 32:35] = C['CHERRY_D']
    grid[10, 32] = C['GLASS_W']
    # Curved stem
    for r in range(4, 10):
        grid[r, int(33 + (10 - r) * 0.4)] = C['STEM']

    apply_outline(grid, C['OUT'])
    return grid

# 10. GOLDEN CROISSANT (prod_food_0010)
def draw_golden_croissant() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'SAUCER':   hex_to_rgba("#F1F5F9"),
        'SAUC_S':   hex_to_rgba("#CBD5E1"),
        'CR_GLD':   hex_to_rgba("#FDE68A"),
        'CR_MID':   hex_to_rgba("#F59E0B"),
        'CR_DRK':   hex_to_rgba("#D97706"),
        'CR_BRN':   hex_to_rgba("#92400E"),
        'JAM_RED':  hex_to_rgba("#DC2626"),
        'JAM_JAR':  hex_to_rgba("#E0F2FE"),
        'KNIFE':    hex_to_rgba("#94A3B8"),
        'BUTTER':   hex_to_rgba("#FEF08A")
    }
    # Ceramic Breakfast Plate (r=46..60, c=6..58)
    draw_ellipse(grid, 53, 32, 7, 26, C['SAUCER'])
    grid[53:60, 8:57] = C['SAUC_S']

    # Jam Pot Jar on right plate (r=40..50, c=46..56)
    draw_rect(grid, 42, 46, 50, 55, C['JAM_JAR'])
    draw_rect(grid, 44, 47, 49, 54, C['JAM_RED'])
    draw_rect(grid, 40, 48, 42, 53, C['CR_MID']) # gold lid

    # Butter Knife resting on left plate (r=48..56, c=8..24)
    draw_rect(grid, 52, 8, 53, 24, C['KNIFE'])
    draw_ellipse(grid, 52, 12, 2, 2, C['BUTTER'])

    # Crescent Croissant Body (curving from (38, 12) through (22, 32) to (38, 52))
    # Outer bulk
    for deg in range(20, 160, 5):
        rad = np.radians(deg)
        cr = int(36 - np.sin(rad) * 16)
        cc = int(32 - np.cos(rad) * 18)
        rad_val = int(5 + np.sin(rad) * 5)
        draw_ellipse(grid, cr, cc, rad_val, rad_val, C['CR_MID'])

    # Flaky Lamination Ridges & Swirls across croissant
    for deg in range(30, 150, 15):
        rad = np.radians(deg)
        cr = int(36 - np.sin(rad) * 16)
        cc = int(32 - np.cos(rad) * 18)
        draw_ellipse(grid, cr, cc, 4, 3, C['CR_GLD'])
        grid[cr + 1, cc] = C['CR_DRK']
        grid[cr + 2, cc] = C['CR_BRN']

    apply_outline(grid, C['OUT'])
    return grid

FOOD_ARTWORKS = [
    ("prod_food_0001", "Delicious Ramen",   "food", draw_delicious_ramen),
    ("prod_food_0002", "Pepperoni Pizza",   "food", draw_pepperoni_pizza),
    ("prod_food_0003", "Sushi Platter",     "food", draw_sushi_platter),
    ("prod_food_0004", "Sweet Cupcake",     "food", draw_sweet_cupcake),
    ("prod_food_0005", "Stacked Pancakes",  "food", draw_stacked_pancakes),
    ("prod_food_0006", "Glazed Donut",      "food", draw_glazed_donut),
    ("prod_food_0007", "Juicy Burger",      "food", draw_juicy_burger),
    ("prod_food_0008", "Taco Supreme",      "food", draw_taco_supreme),
    ("prod_food_0009", "Ice Cream Sundae",  "food", draw_ice_cream_sundae),
    ("prod_food_0010", "Golden Croissant",  "food", draw_golden_croissant),
]
