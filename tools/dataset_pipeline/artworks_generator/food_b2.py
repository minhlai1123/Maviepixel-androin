"""
Food category artwork generators: prod_food_0011 to prod_food_0050 (40 artworks).
All artworks strictly maintain 10-15 colors, clean pixel-art outlines, and distinct silhouettes.
"""

import numpy as np
from .common import (
    hex_to_rgba, apply_outline, draw_ellipse, draw_rect,
    draw_circle, draw_ring, draw_line, draw_triangle
)

# 11. FRENCH BAGUETTE (prod_food_0011)
def draw_french_baguette() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'BOARD_DK':  hex_to_rgba("#451A03"),
        'BOARD_M':   hex_to_rgba("#78350F"),
        'BOARD_L':   hex_to_rgba("#B45309"),
        'CRUST_DK':  hex_to_rgba("#9A3412"),
        'CRUST_M':   hex_to_rgba("#D97706"),
        'CRUST_GLD': hex_to_rgba("#F59E0B"),
        'CRUMB_CRM': hex_to_rgba("#FEF3C7"),
        'FLOUR_WHT': hex_to_rgba("#FFFFFF"),
        'BUTTER_YEL':hex_to_rgba("#FACC15"),
        'HERB_GRN':  hex_to_rgba("#15803D"),
    }
    # Rustic wooden cutting board
    draw_rect(grid, 12, 10, 56, 54, C['BOARD_M'])
    grid[12:16, 10:54] = C['BOARD_L']
    grid[50:56, 10:54] = C['BOARD_DK']
    # Long diagonal crusty baguette loaf
    draw_line(grid, 48, 14, 18, 50, C['CRUST_DK'], 8)
    draw_line(grid, 48, 14, 18, 50, C['CRUST_M'], 6)
    draw_line(grid, 48, 14, 18, 50, C['CRUST_GLD'], 4)
    # Diagonal score cuts revealing tender pale crumb
    for (sr, sc) in [(42, 22), (36, 28), (30, 34), (24, 40)]:
        draw_line(grid, sr+3, sc-2, sr-3, sc+2, C['CRUMB_CRM'], 2)
        grid[sr, sc] = C['FLOUR_WHT']
    # Small dish of butter with herb sprig
    draw_circle(grid, 22, 18, 5, C['FLOUR_WHT'])
    draw_circle(grid, 22, 18, 3, C['BUTTER_YEL'])
    grid[22, 18] = C['HERB_GRN']
    apply_outline(grid, C['OUT'])
    return grid

# 12. PRETZEL KNOT (prod_food_0012)
def draw_pretzel_knot() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'BG_WOOD':   hex_to_rgba("#78350F"),
        'CRUST_DK':  hex_to_rgba("#451A03"),
        'CRUST_D':   hex_to_rgba("#7C2D12"),
        'CRUST_M':   hex_to_rgba("#B45309"),
        'CRUST_GLD': hex_to_rgba("#D97706"),
        'SALT_WHT':  hex_to_rgba("#FFFFFF"),
        'SALT_CRM':  hex_to_rgba("#FEF9C3"),
        'MUSTARD_Y': hex_to_rgba("#FACC15"),
        'DISH_WHT':  hex_to_rgba("#E2E8F0"),
    }
    # Checkered or wooden table
    draw_rect(grid, 52, 0, 63, 63, C['BG_WOOD'])
    # Pretzel intertwined knot loops
    draw_circle(grid, 26, 24, 10, C['CRUST_M'])
    draw_circle(grid, 26, 24, 5, C['OUT'])
    draw_circle(grid, 26, 40, 10, C['CRUST_M'])
    draw_circle(grid, 26, 40, 5, C['OUT'])
    draw_ellipse(grid, 34, 32, 12, 16, C['CRUST_D'])
    grid[22:36, 20:44] = np.where(grid[22:36, 20:44] == C['CRUST_D'], C['CRUST_GLD'], grid[22:36, 20:44])
    # Dark baked sheen bottom
    grid[38:44, 20:44] = C['CRUST_DK']
    # Coarse sea salt crystals
    salt_spots = [(20, 20), (22, 28), (20, 36), (22, 44), (32, 22), (34, 42), (40, 32), (28, 32)]
    for (sr, sc) in salt_spots:
        grid[sr, sc] = C['SALT_WHT']
        grid[sr+1, sc] = C['SALT_CRM']
    # Mustard dipping cup
    draw_circle(grid, 46, 50, 6, C['DISH_WHT'])
    draw_circle(grid, 46, 50, 4, C['MUSTARD_Y'])
    apply_outline(grid, C['OUT'])
    return grid

# 13. CHEESE WEDGE (prod_food_0013)
def draw_cheese_wedge() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
        'RIND_ORG':  hex_to_rgba("#EA580C"),
        'CHEESE_HI': hex_to_rgba("#FEF08A"),
        'CHEESE_YEL':hex_to_rgba("#FACC15"),
        'CHEESE_GLD':hex_to_rgba("#EAB308"),
        'CHEESE_AMB':hex_to_rgba("#D97706"),
        'HOLE_DK':   hex_to_rgba("#B45309"),
        'GRAPE_PURP':hex_to_rgba("#7E22CE"),
        'GRAPE_LGT': hex_to_rgba("#C084FC"),
    }
    # Ceramic plate
    draw_ellipse(grid, 42, 32, 14, 28, C['PLATE_SHD'])
    draw_ellipse(grid, 40, 32, 12, 25, C['PLATE_WHT'])
    # Triangular Swiss / Emmental cheese wedge
    draw_triangle(grid, (20, 14), (38, 48), (20, 48), C['CHEESE_HI'])
    grid[22:36, 18:46] = C['CHEESE_YEL']
    # Wedge side face
    draw_rect(grid, 20, 48, 38, 52, C['RIND_ORG'])
    draw_triangle(grid, (20, 14), (36, 14), (38, 48), C['CHEESE_AMB'])
    # Cheese eyes / air holes
    draw_ellipse(grid, 26, 28, 3, 4, C['HOLE_DK'])
    grid[25, 27:30] = C['CHEESE_GLD']
    draw_ellipse(grid, 32, 38, 2, 3, C['HOLE_DK'])
    draw_circle(grid, 24, 42, 2, C['HOLE_DK'])
    # Cluster of grapes beside cheese
    draw_circle(grid, 44, 18, 4, C['GRAPE_PURP'])
    grid[43, 17] = C['GRAPE_LGT']
    draw_circle(grid, 46, 24, 3, C['GRAPE_PURP'])
    apply_outline(grid, C['OUT'])
    return grid

# 14. FRIED EGG & BACON (prod_food_0014)
def draw_fried_egg_bacon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'PAN_DK':    hex_to_rgba("#18181B"),
        'PAN_STL':   hex_to_rgba("#334155"),
        'WHITE_L':   hex_to_rgba("#FFFFFF"),
        'WHITE_CRM': hex_to_rgba("#FEF9C3"),
        'YOLK_HI':   hex_to_rgba("#FEF08A"),
        'YOLK_ORG':  hex_to_rgba("#F97316"),
        'YOLK_YEL':  hex_to_rgba("#FACC15"),
        'BACON_RED': hex_to_rgba("#B91C1C"),
        'BACON_FAT': hex_to_rgba("#FCA5A5"),
        'BACON_CRISP':hex_to_rgba("#7F1D1D"),
    }
    # Cast iron skillet pan
    draw_circle(grid, 32, 32, 24, C['PAN_DK'])
    draw_circle(grid, 32, 32, 21, C['PAN_STL'])
    # Skillet handle
    draw_line(grid, 32, 53, 32, 63, C['PAN_DK'], 5)
    # Fried egg albumen white
    draw_ellipse(grid, 30, 24, 11, 13, C['WHITE_CRM'])
    draw_ellipse(grid, 29, 23, 9, 11, C['WHITE_L'])
    # Sunny side up yolk
    draw_circle(grid, 28, 24, 5, C['YOLK_ORG'])
    draw_circle(grid, 27, 23, 4, C['YOLK_YEL'])
    grid[26, 22] = C['YOLK_HI']
    # Wavy strips of sizzling bacon
    for c_off, r_off in [(38, 16), (44, 20)]:
        for c in range(24, 48):
            r = int(r_off + np.sin(c * 0.4) * 3)
            grid[r:r+3, c] = C['BACON_RED']
            grid[r+1, c] = C['BACON_FAT']
            if c % 5 == 0: grid[r, c] = C['BACON_CRISP']
    apply_outline(grid, C['OUT'])
    return grid

# 15. HOT DOG (prod_food_0015)
def draw_hot_dog() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'BUN_HI':    hex_to_rgba("#FEF08A"),
        'BUN_M':     hex_to_rgba("#F59E0B"),
        'BUN_D':     hex_to_rgba("#D97706"),
        'SAUSAGE_RED':hex_to_rgba("#B91C1C"),
        'SAUSAGE_D': hex_to_rgba("#7F1D1D"),
        'MUSTARD_YEL':hex_to_rgba("#FACC15"),
        'RELISH_GRN':hex_to_rgba("#15803D"),
        'KETCHUP_RED':hex_to_rgba("#EF4444"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
    }
    # Oval serving plate
    draw_ellipse(grid, 40, 32, 14, 28, C['PLATE_SHD'])
    draw_ellipse(grid, 38, 32, 12, 26, C['PLATE_WHT'])
    # Golden baked hot dog bun
    draw_ellipse(grid, 34, 32, 8, 22, C['BUN_D'])
    grid[30:36, 12:52] = C['BUN_M']
    grid[28:32, 16:48] = C['BUN_HI']
    # Grilled frankfurter sausage nestled in bun
    draw_line(grid, 34, 8, 34, 56, C['SAUSAGE_RED'], 5)
    grid[35:37, 8:56] = C['SAUSAGE_D']
    # Wavy zig-zag mustard & ketchup squeeze
    for c in range(14, 50):
        rm = int(32 + np.sin(c * 0.6) * 3)
        grid[rm, c] = C['MUSTARD_YEL']
        grid[rm+1, c] = C['KETCHUP_RED']
        if c % 4 == 0: grid[rm-1, c] = C['RELISH_GRN']
    apply_outline(grid, C['OUT'])
    return grid

# 16. FRENCH TACO (prod_food_0016)
def draw_french_taco() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'WRAP_HI':   hex_to_rgba("#FEF9C3"),
        'WRAP_M':    hex_to_rgba("#FDE68A"),
        'WRAP_D':    hex_to_rgba("#F59E0B"),
        'GRILL_BRN': hex_to_rgba("#78350F"),
        'CHEESE_M':  hex_to_rgba("#FACC15"),
        'MEAT_BRN':  hex_to_rgba("#9A3412"),
        'FRIES_GLD': hex_to_rgba("#EAB308"),
        'FRIES_HI':  hex_to_rgba("#FEF08A"),
        'PAPER_WHT': hex_to_rgba("#F8FAFC"),
        'PAPER_BLU': hex_to_rgba("#3B82F6"),
    }
    # Checkered deli paper wrapper
    draw_rect(grid, 44, 10, 58, 54, C['PAPER_WHT'])
    for c in range(12, 52, 8): grid[46:56, c:c+4] = C['PAPER_BLU']
    # Rectangular pressed toasted taco pouch
    draw_rect(grid, 20, 14, 46, 50, C['WRAP_M'])
    grid[20:24, 14:50] = C['WRAP_HI']
    grid[42:46, 14:50] = C['WRAP_D']
    # Panini grill press crosshatch marks
    for c in range(18, 48, 6):
        draw_line(grid, 22, c, 44, c+4, C['GRILL_BRN'], 1)
        draw_line(grid, 22, c+4, 44, c, C['GRILL_BRN'], 1)
    # Melty cheese & french fries peeking out of cut corner
    draw_triangle(grid, (20, 14), (28, 14), (20, 24), C['CHEESE_M'])
    grid[22:25, 16:19] = C['FRIES_GLD']
    grid[23, 17] = C['FRIES_HI']
    grid[25:27, 15:18] = C['MEAT_BRN']
    apply_outline(grid, C['OUT'])
    return grid

# 17. DIM SUM BAO (prod_food_0017)
def draw_dim_sum_bao() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BAMBOO_DK': hex_to_rgba("#78350F"),
        'BAMBOO_M':  hex_to_rgba("#B45309"),
        'BAMBOO_L':  hex_to_rgba("#D97706"),
        'LINER_WHT': hex_to_rgba("#E2E8F0"),
        'BAO_HI':    hex_to_rgba("#FFFFFF"),
        'BAO_M':     hex_to_rgba("#F8FAFC"),
        'BAO_SHD':   hex_to_rgba("#CBD5E1"),
        'PLEAT_GRY': hex_to_rgba("#94A3B8"),
        'STEAM_PUFF':hex_to_rgba("#F1F5F9"),
    }
    # Bamboo steamer basket
    draw_ellipse(grid, 44, 32, 12, 26, C['BAMBOO_DK'])
    grid[40:48, 8:56] = C['BAMBOO_M']
    grid[38:42, 10:54] = C['BAMBOO_L']
    # Steamer paper liner
    draw_ellipse(grid, 42, 32, 8, 20, C['LINER_WHT'])
    # Fluffy steamed baozi bun
    draw_ellipse(grid, 34, 32, 12, 16, C['BAO_M'])
    grid[24:32, 22:42] = C['BAO_HI']
    grid[38:44, 18:46] = C['BAO_SHD']
    # Twisted pleated folds on top
    for ang in range(0, 360, 45):
        rad = np.radians(ang)
        r_f = int(28 + np.sin(rad) * 6)
        c_f = int(32 + np.cos(rad) * 6)
        draw_line(grid, 28, 32, r_f, c_f, C['PLEAT_GRY'], 1)
    # Whimsical steam curls rising
    draw_ellipse(grid, 16, 26, 6, 3, C['STEAM_PUFF'])
    draw_ellipse(grid, 12, 36, 5, 3, C['STEAM_PUFF'])
    apply_outline(grid, C['OUT'])
    return grid

# 18. DUMPLINGS GYOZA (prod_food_0018)
def draw_dumplings_gyoza() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'DISH_WHT':  hex_to_rgba("#F8FAFC"),
        'DISH_SHD':  hex_to_rgba("#CBD5E1"),
        'GYOZA_HI':  hex_to_rgba("#FFFFFF"),
        'GYOZA_CRM': hex_to_rgba("#FEF9C3"),
        'CRUST_GLD': hex_to_rgba("#D97706"),
        'CRUST_DK':  hex_to_rgba("#78350F"),
        'SAUCE_BLK': hex_to_rgba("#18181B"),
        'CHILI_RED': hex_to_rgba("#DC2626"),
        'SCALLION':  hex_to_rgba("#16A34A"),
    }
    # Long rectangular serving plate
    draw_rect(grid, 18, 10, 52, 54, C['DISH_SHD'])
    draw_rect(grid, 20, 12, 50, 52, C['DISH_WHT'])
    # Three pan-fried gyoza dumplings with crispy golden bottoms
    for idx, r in enumerate([24, 34, 44]):
        # Crescent dumpling
        draw_ellipse(grid, r, 30, 4, 14, C['GYOZA_CRM'])
        grid[r-2:r, 18:42] = C['GYOZA_HI']
        # Pan-seared brown crispy skirt
        grid[r+2:r+4, 18:42] = C['CRUST_GLD']
        grid[r+3, 22:38] = C['CRUST_DK']
        # Scallion garnish on top
        grid[r-1, 26] = C['SCALLION']
        grid[r-1, 34] = C['SCALLION']
    # Dipping dish with soy sauce & chili oil
    draw_circle(grid, 34, 50, 5, C['DISH_SHD'])
    draw_circle(grid, 34, 50, 3, C['SAUCE_BLK'])
    grid[34, 49] = C['CHILI_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 19. BURRITO BOWL (prod_food_0019)
def draw_burrito_bowl() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BOWL_TERRA':hex_to_rgba("#EA580C"),
        'BOWL_D':    hex_to_rgba("#9A3412"),
        'RICE_WHT':  hex_to_rgba("#FFFFFF"),
        'BEAN_BLK':  hex_to_rgba("#18181B"),
        'CORN_YEL':  hex_to_rgba("#FACC15"),
        'PICO_RED':  hex_to_rgba("#DC2626"),
        'GUAC_GRN':  hex_to_rgba("#4ADE80"),
        'GUAC_D':    hex_to_rgba("#15803D"),
        'SOUR_CRM':  hex_to_rgba("#FEF9C3"),
    }
    # Terracotta ceramic bowl
    draw_ellipse(grid, 44, 32, 14, 26, C['BOWL_D'])
    draw_ellipse(grid, 40, 32, 12, 24, C['BOWL_TERRA'])
    # Base layer of cilantro-lime rice
    draw_ellipse(grid, 36, 32, 10, 20, C['RICE_WHT'])
    # Segmented delicious toppings
    # Black beans
    draw_circle(grid, 32, 22, 5, C['BEAN_BLK'])
    # Sweet corn
    draw_circle(grid, 32, 42, 5, C['CORN_YEL'])
    # Tomato pico de gallo
    draw_circle(grid, 42, 26, 5, C['PICO_RED'])
    # Guacamole mound
    draw_circle(grid, 40, 38, 5, C['GUAC_GRN'])
    grid[41:44, 37:41] = C['GUAC_D']
    # Dollop of sour cream in dead center
    draw_circle(grid, 36, 32, 3, C['SOUR_CRM'])
    apply_outline(grid, C['OUT'])
    return grid

# 20. NACHOS SUPREME (prod_food_0020)
def draw_nachos_supreme() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'WALL_OCHRE':hex_to_rgba("#FEF3C7"),
        'TABLE_WOOD':hex_to_rgba("#78350F"),
        'PLATTER_D': hex_to_rgba("#475569"),
        'PLATTER_W': hex_to_rgba("#CBD5E1"),
        'CHIP_GLD':  hex_to_rgba("#EAB308"),
        'CHIP_HI':   hex_to_rgba("#FEF08A"),
        'CHEESE_M':  hex_to_rgba("#F59E0B"),
        'CHEESE_ORG':hex_to_rgba("#EA580C"),
        'JALAP_GRN': hex_to_rgba("#16A34A"),
        'OLIVE_BLK': hex_to_rgba("#18181B"),
        'SALSA_RED': hex_to_rgba("#DC2626"),
        'SOUR_CRM':  hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['WALL_OCHRE'])
    draw_rect(grid, 47, 0, 63, 63, C['TABLE_WOOD'])
    # Round platter
    draw_ellipse(grid, 44, 32, 14, 28, C['PLATTER_D'])
    draw_ellipse(grid, 42, 32, 12, 26, C['PLATTER_W'])
    # Pile of crisp tortilla chip triangles
    for (tr, tc) in [(34, 20), (32, 32), (34, 44), (42, 24), (44, 40), (28, 26), (28, 38)]:
        draw_triangle(grid, (tr-6, tc), (tr+4, tc-6), (tr+4, tc+6), C['CHIP_GLD'])
        grid[tr-2:tr+2, tc-2:tc+2] = C['CHIP_HI']
    # Melted gooey nacho cheese drizzled all over
    for c in range(18, 48, 5):
        draw_line(grid, 32, c, 44, c+2, C['CHEESE_M'], 2)
        grid[38, c+1] = C['CHEESE_ORG']
    # Sliced jalapeños, black olives & salsa dots
    draw_circle(grid, 34, 28, 2, C['JALAP_GRN'])
    draw_circle(grid, 40, 36, 2, C['JALAP_GRN'])
    draw_circle(grid, 36, 42, 2, C['OLIVE_BLK'])
    draw_circle(grid, 38, 22, 2, C['SALSA_RED'])
    # Dollop of sour cream on top
    draw_circle(grid, 28, 32, 4, C['SOUR_CRM'])
    apply_outline(grid, C['OUT'])
    return grid

# 21. CALIFORNIA ROLL (prod_food_0021)
def draw_california_roll() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'MAT_BAMBOO':hex_to_rgba("#B45309"),
        'RICE_WHT':  hex_to_rgba("#FFFFFF"),
        'RICE_CRM':  hex_to_rgba("#F8FAFC"),
        'SESAME_BLK':hex_to_rgba("#18181B"),
        'NORI_DK':   hex_to_rgba("#064E3B"),
        'CRAB_RED':  hex_to_rgba("#EF4444"),
        'CRAB_WHT':  hex_to_rgba("#FECDD3"),
        'AVOCADO_G': hex_to_rgba("#84CC16"),
        'CUCUMBER':  hex_to_rgba("#22C55E"),
        'WASABI_GRN':hex_to_rgba("#A3E635"),
        'GINGER_PNK':hex_to_rgba("#F472B6"),
    }
    # Bamboo sushi mat
    draw_rect(grid, 48, 6, 60, 58, C['MAT_BAMBOO'])
    # Round inside-out sushi roll slice (uramaki)
    draw_circle(grid, 30, 32, 16, C['RICE_WHT'])
    grid[20:40, 20:44] = np.where(grid[20:40, 20:44] == C['RICE_WHT'], C['RICE_CRM'], grid[20:40, 20:44])
    # Toasted black sesame seeds on outer rice
    for (sr, sc) in [(18, 28), (20, 38), (42, 26), (40, 36), (30, 18), (30, 46)]:
        grid[sr, sc] = C['SESAME_BLK']
    # Inner dark green nori ring
    draw_ring(grid, 30, 32, 10, 2, C['NORI_DK'])
    # Core fillings: Crab stick, creamy avocado, crisp cucumber
    draw_ellipse(grid, 28, 29, 3, 4, C['CRAB_RED'])
    grid[28, 28:30] = C['CRAB_WHT']
    draw_ellipse(grid, 28, 35, 3, 3, C['AVOCADO_G'])
    draw_ellipse(grid, 33, 32, 3, 4, C['CUCUMBER'])
    # Wasabi quenelle & pickled pink ginger on side
    draw_circle(grid, 52, 18, 4, C['WASABI_GRN'])
    draw_ellipse(grid, 52, 46, 3, 5, C['GINGER_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 22. NIGIRI TUNA (prod_food_0022)
def draw_nigiri_tuna() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BOARD_WOOD':hex_to_rgba("#78350F"),
        'BOARD_L':   hex_to_rgba("#B45309"),
        'RICE_WHT':  hex_to_rgba("#FFFFFF"),
        'RICE_SHD':  hex_to_rgba("#CBD5E1"),
        'TUNA_DK':   hex_to_rgba("#881337"),
        'TUNA_RED':  hex_to_rgba("#BE123C"),
        'TUNA_HI':   hex_to_rgba("#FB7185"),
        'NORI_STRIP':hex_to_rgba("#064E3B"),
        'WASABI':    hex_to_rgba("#84CC16"),
    }
    # Geta wooden serving block
    draw_rect(grid, 44, 8, 58, 56, C['BOARD_WOOD'])
    grid[44:47, 8:56] = C['BOARD_L']
    # Hand-pressed oval rice pillow (shari)
    draw_ellipse(grid, 38, 32, 8, 18, C['RICE_SHD'])
    draw_ellipse(grid, 36, 32, 7, 16, C['RICE_WHT'])
    # Glossy jewel-red maguro tuna slice draped on top (neta)
    draw_ellipse(grid, 30, 32, 7, 22, C['TUNA_DK'])
    draw_ellipse(grid, 28, 32, 6, 20, C['TUNA_RED'])
    grid[26:29, 18:46] = C['TUNA_HI']
    # Delicate diagonal knife score line
    draw_line(grid, 26, 22, 32, 38, C['TUNA_DK'], 1)
    # Wasabi dot on wood
    draw_circle(grid, 50, 48, 3, C['WASABI'])
    apply_outline(grid, C['OUT'])
    return grid

# 23. TEMPURA SHRIMP (prod_food_0023)
def draw_tempura_shrimp() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'DISH_BLU':  hex_to_rgba("#1E3A8A"),
        'DISH_WHT':  hex_to_rgba("#F8FAFC"),
        'BATTER_HI': hex_to_rgba("#FEF08A"),
        'BATTER_GLD':hex_to_rgba("#FACC15"),
        'BATTER_AMB':hex_to_rgba("#EAB308"),
        'BATTER_CRN':hex_to_rgba("#CA8A04"),
        'TAIL_RED':  hex_to_rgba("#DC2626"),
        'TAIL_PNK':  hex_to_rgba("#F87171"),
        'DIP_D':     hex_to_rgba("#451A03"),
    }
    # Japanese ceramic plate
    draw_rect(grid, 16, 8, 52, 56, C['DISH_BLU'])
    draw_rect(grid, 18, 10, 50, 54, C['DISH_WHT'])
    # Golden lacy fried tempura batter body
    draw_line(grid, 44, 18, 22, 46, C['BATTER_AMB'], 8)
    draw_line(grid, 44, 18, 22, 46, C['BATTER_GLD'], 6)
    grid[24:42, 22:42] = np.where(grid[24:42, 22:42] == C['BATTER_GLD'], C['BATTER_HI'], grid[24:42, 22:42])
    # Crispy tempura flakes (tenkasu) texture
    for (fr, fc) in [(28, 28), (34, 34), (40, 24), (26, 40), (32, 22)]:
        grid[fr, fc] = C['BATTER_CRN']
    # Shrimp fanned tail protruding
    draw_triangle(grid, (44, 18), (52, 12), (48, 24), C['TAIL_RED'])
    grid[46:49, 16:20] = C['TAIL_PNK']
    # Tentsuyu dipping sauce bowl
    draw_circle(grid, 24, 18, 5, C['DIP_D'])
    apply_outline(grid, C['OUT'])
    return grid

# 24. BEEF STEAK (prod_food_0024)
def draw_beef_steak() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
        'CHAR_BLK':  hex_to_rgba("#09090B"),
        'CRUST_DK':  hex_to_rgba("#451A03"),
        'MEAT_BRN':  hex_to_rgba("#78350F"),
        'MEAT_PINK': hex_to_rgba("#BE123C"),
        'ROSEMARY':  hex_to_rgba("#15803D"),
        'BUTTER_GLD':hex_to_rgba("#FDE047"),
        'PEPPER_DK': hex_to_rgba("#27272A"),
    }
    # Round white dining plate
    draw_ellipse(grid, 40, 32, 16, 26, C['PLATE_SHD'])
    draw_ellipse(grid, 38, 32, 14, 24, C['PLATE_WHT'])
    # Seared ribeye/strip steak
    draw_ellipse(grid, 36, 32, 9, 18, C['CRUST_DK'])
    grid[32:38, 18:46] = C['MEAT_BRN']
    # Diamond crosshatch grill sear marks
    for c in range(20, 44, 6):
        draw_line(grid, 30, c, 42, c+4, C['CHAR_BLK'], 1)
        draw_line(grid, 30, c+4, 42, c, C['CHAR_BLK'], 1)
    # Melting garlic-herb compound butter pat on steak
    draw_rect(grid, 34, 30, 38, 36, C['BUTTER_GLD'])
    # Fresh rosemary sprig
    draw_line(grid, 42, 22, 30, 16, C['ROSEMARY'], 2)
    # Coarse black pepper specks
    for (pr, pc) in [(34, 24), (36, 40), (32, 38), (38, 28)]: grid[pr, pc] = C['PEPPER_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 25. BBQ RIBS (prod_food_0025)
def draw_bbq_ribs() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'BOARD_WOOD':hex_to_rgba("#78350F"),
        'BOARD_D':   hex_to_rgba("#451A03"),
        'BONE_WHT':  hex_to_rgba("#F8FAFC"),
        'BONE_SHD':  hex_to_rgba("#CBD5E1"),
        'GLAZE_DK':  hex_to_rgba("#4C0519"),
        'GLAZE_RED': hex_to_rgba("#881337"),
        'GLAZE_HI':  hex_to_rgba("#BE123C"),
        'CHAR_BLK':  hex_to_rgba("#18181B"),
        'HERB':      hex_to_rgba("#16A34A"),
    }
    # Rustic barbecue board
    draw_rect(grid, 16, 8, 54, 56, C['BOARD_WOOD'])
    grid[48:54, 8:56] = C['BOARD_D']
    # Rack of ribs (four protruding rib bones)
    for c in [16, 26, 36, 46]:
        draw_rect(grid, 18, c, 26, c+4, C['BONE_SHD'])
        grid[18:22, c:c+4] = C['BONE_WHT']
    # Sticky caramelized glossy barbecued meat slab
    draw_rect(grid, 24, 12, 46, 52, C['GLAZE_DK'])
    grid[26:42, 14:50] = C['GLAZE_RED']
    grid[28:36, 18:46] = C['GLAZE_HI']
    # Charred smoky grill edges
    for r in [28, 36, 42]:
        for c in range(16, 48, 8): grid[r, c:c+3] = C['CHAR_BLK']
    # Chopped parsley garnish
    grid[32, 28] = C['HERB']
    grid[30, 38] = C['HERB']
    apply_outline(grid, C['OUT'])
    return grid

# 26. ROASTED CHICKEN (prod_food_0026)
def draw_roasted_chicken() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'PLATTER_W': hex_to_rgba("#F8FAFC"),
        'PLATTER_S': hex_to_rgba("#CBD5E1"),
        'SKIN_DK':   hex_to_rgba("#78350F"),
        'SKIN_AMB':  hex_to_rgba("#B45309"),
        'SKIN_GLD':  hex_to_rgba("#EA580C"),
        'SKIN_HI':   hex_to_rgba("#F59E0B"),
        'BONE_WHT':  hex_to_rgba("#FFFFFF"),
        'CARROT_O':  hex_to_rgba("#F97316"),
        'HERB_G':    hex_to_rgba("#15803D"),
    }
    # Oval platter
    draw_ellipse(grid, 42, 32, 14, 28, C['PLATTER_S'])
    draw_ellipse(grid, 40, 32, 12, 26, C['PLATTER_W'])
    # Golden roasted plump bird body
    draw_ellipse(grid, 34, 30, 11, 16, C['SKIN_AMB'])
    grid[28:36, 20:38] = C['SKIN_GLD']
    grid[26:30, 24:34] = C['SKIN_HI']
    # Drumstick leg trussed up
    draw_ellipse(grid, 36, 44, 6, 8, C['SKIN_AMB'])
    grid[34:38, 42:48] = C['SKIN_GLD']
    # Drumstick bone with white frill
    draw_rect(grid, 34, 50, 38, 56, C['BONE_WHT'])
    # Roasted carrots and parsley garnish around
    draw_ellipse(grid, 46, 20, 2, 5, C['CARROT_O'])
    draw_ellipse(grid, 46, 36, 2, 5, C['CARROT_O'])
    grid[42, 18] = C['HERB_G']
    grid[44, 44] = C['HERB_G']
    apply_outline(grid, C['OUT'])
    return grid

# 27. BOWL OF PHO (prod_food_0027)
def draw_bowl_of_pho() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BOWL_BLU':  hex_to_rgba("#1D4ED8"),
        'BOWL_WHT':  hex_to_rgba("#FFFFFF"),
        'BROTH_AMB': hex_to_rgba("#9A3412"),
        'BROTH_GLD': hex_to_rgba("#D97706"),
        'NOODLE_WHT':hex_to_rgba("#FEF9C3"),
        'BEEF_RED':  hex_to_rgba("#881337"),
        'SCALLION_G':hex_to_rgba("#16A34A"),
        'HERB_MINT': hex_to_rgba("#4ADE80"),
        'CHOPSTICK': hex_to_rgba("#78350F"),
    }
    # Ceramic Asian soup bowl
    draw_ellipse(grid, 42, 32, 14, 26, C['BOWL_BLU'])
    draw_ellipse(grid, 38, 32, 12, 24, C['BOWL_WHT'])
    # Rich aromatic amber beef broth
    draw_ellipse(grid, 36, 32, 10, 21, C['BROTH_AMB'])
    grid[32:38, 16:48] = C['BROTH_GLD']
    # Silky rice noodles
    for r in range(30, 42, 3): grid[r, 20:44] = C['NOODLE_WHT']
    # Tender thin slices of beef
    draw_ellipse(grid, 34, 24, 3, 5, C['BEEF_RED'])
    draw_ellipse(grid, 38, 30, 3, 5, C['BEEF_RED'])
    # Chopped scallions & cilantro mint
    for (hr, hc) in [(32, 34), (34, 40), (38, 38), (30, 28)]:
        grid[hr, hc] = C['SCALLION_G']
        grid[hr, hc+1] = C['HERB_MINT']
    # Wooden chopsticks resting across rim
    draw_line(grid, 22, 16, 32, 54, C['CHOPSTICK'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 28. SPAGHETTI BOLOGNESE (prod_food_0028)
def draw_spaghetti_bolognese() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
        'PASTA_YEL': hex_to_rgba("#FDE047"),
        'PASTA_GLD': hex_to_rgba("#EAB308"),
        'SAUCE_RED': hex_to_rgba("#B91C1C"),
        'SAUCE_DK':  hex_to_rgba("#7F1D1D"),
        'MEAT_CRUMB':hex_to_rgba("#78350F"),
        'PARMESAN':  hex_to_rgba("#FFFFFF"),
        'BASIL_GRN': hex_to_rgba("#15803D"),
    }
    # Deep rim pasta bowl
    draw_ellipse(grid, 40, 32, 16, 26, C['PLATE_SHD'])
    draw_ellipse(grid, 38, 32, 14, 24, C['PLATE_WHT'])
    # Swirled twirled mound of golden spaghetti
    draw_circle(grid, 34, 32, 12, C['PASTA_GLD'])
    grid[26:38, 22:42] = C['PASTA_YEL']
    # Rich hearty Bolognese ragù meat sauce poured on top
    draw_circle(grid, 32, 32, 8, C['SAUCE_RED'])
    grid[34:38, 26:38] = C['SAUCE_DK']
    grid[30:34, 28:36] = C['MEAT_CRUMB']
    # Grated parmesan cheese dusting
    for (pr, pc) in [(30, 26), (32, 34), (28, 32), (34, 28), (36, 34)]:
        grid[pr, pc] = C['PARMESAN']
    # Fresh basil leaf sprig on crown
    draw_ellipse(grid, 25, 32, 3, 2, C['BASIL_GRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 29. LASAGNA SLICE (prod_food_0029)
def draw_lasagna_slice() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
        'CHEESE_HI': hex_to_rgba("#FEF08A"),
        'CHEESE_GLD':hex_to_rgba("#F59E0B"),
        'CHEESE_BRN':hex_to_rgba("#B45309"),
        'PASTA_SHT': hex_to_rgba("#FDE68A"),
        'RICOTTA_W': hex_to_rgba("#FFFFFF"),
        'RAGU_RED':  hex_to_rgba("#B91C1C"),
        'BASIL_G':   hex_to_rgba("#16A34A"),
    }
    # Plate
    draw_ellipse(grid, 44, 32, 12, 26, C['PLATE_SHD'])
    draw_ellipse(grid, 42, 32, 10, 24, C['PLATE_WHT'])
    # Layered square slice of lasagna
    draw_rect(grid, 24, 16, 44, 48, C['CHEESE_GLD'])
    # Bubbled melted golden cheese crust on top
    grid[24:28, 16:48] = C['CHEESE_HI']
    grid[26:28, 24:40] = C['CHEESE_BRN']
    # Distinct cut cross-section layers on side
    grid[30:32, 16:48] = C['PASTA_SHT']
    grid[32:35, 16:48] = C['RAGU_RED']
    grid[35:37, 16:48] = C['RICOTTA_W']
    grid[37:39, 16:48] = C['PASTA_SHT']
    grid[39:42, 16:48] = C['RAGU_RED']
    grid[42:44, 16:48] = C['PASTA_SHT']
    # Basil garnish
    draw_circle(grid, 22, 32, 3, C['BASIL_G'])
    apply_outline(grid, C['OUT'])
    return grid

# 30. PEPPERONI CALZONE (prod_food_0030)
def draw_pepperoni_calzone() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'BOARD_WOOD':hex_to_rgba("#78350F"),
        'CRUST_HI':  hex_to_rgba("#FEF08A"),
        'CRUST_GLD': hex_to_rgba("#F59E0B"),
        'CRUST_D':   hex_to_rgba("#D97706"),
        'CRUST_DK':  hex_to_rgba("#9A3412"),
        'CHEESE_OOZ':hex_to_rgba("#FEF9C3"),
        'PEPPERONI': hex_to_rgba("#DC2626"),
        'MARINARA':  hex_to_rgba("#B91C1C"),
        'CUP_WHT':   hex_to_rgba("#F8FAFC"),
    }
    # Pizza peel wooden surface
    draw_rect(grid, 50, 0, 63, 63, C['BOARD_WOOD'])
    # Golden folded crescent turnover crust
    draw_ellipse(grid, 34, 30, 12, 22, C['CRUST_D'])
    draw_ellipse(grid, 32, 28, 10, 18, C['CRUST_GLD'])
    grid[26:30, 18:38] = C['CRUST_HI']
    # Braided/crimped dough edge
    for c in range(12, 50, 4):
        draw_circle(grid, 42, c, 3, C['CRUST_DK'])
    # Slit cut with oozing mozzarella cheese & pepperoni peeking
    draw_line(grid, 30, 24, 30, 36, C['CHEESE_OOZ'], 2)
    grid[29, 28:32] = C['PEPPERONI']
    # Small dipping cup of red marinara sauce
    draw_circle(grid, 24, 50, 6, C['CUP_WHT'])
    draw_circle(grid, 24, 50, 4, C['MARINARA'])
    apply_outline(grid, C['OUT'])
    return grid

# 31. CHOCOLATE CAKE (prod_food_0031)
def draw_chocolate_cake() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
        'FUDGE_DK':  hex_to_rgba("#2E1004"),
        'FUDGE_M':   hex_to_rgba("#451A03"),
        'FUDGE_GLZ': hex_to_rgba("#78350F"),
        'CAKE_CRUMB':hex_to_rgba("#3B1D0E"),
        'BERRY_RED': hex_to_rgba("#DC2626"),
        'MINT_GRN':  hex_to_rgba("#22C55E"),
        'CREAM_WHT': hex_to_rgba("#FFFFFF"),
    }
    # Serving plate
    draw_ellipse(grid, 44, 32, 12, 26, C['PLATE_SHD'])
    draw_ellipse(grid, 42, 32, 10, 24, C['PLATE_WHT'])
    # Triangular wedge of rich dark chocolate layer cake
    draw_triangle(grid, (20, 16), (42, 48), (20, 48), C['FUDGE_M'])
    # Glossy chocolate mirror glaze topping
    draw_line(grid, 20, 16, 20, 48, C['FUDGE_DK'], 4)
    grid[19:21, 22:42] = C['FUDGE_GLZ']
    # Cake interior sponge crumbs & fudge filling line
    grid[26:38, 24:46] = C['CAKE_CRUMB']
    draw_line(grid, 30, 24, 30, 46, C['FUDGE_DK'], 2)
    # Ripe raspberry & mint sprig garnish on top
    draw_circle(grid, 18, 40, 4, C['BERRY_RED'])
    grid[16, 42] = C['MINT_GRN']
    # Swirl of whipped cream beside slice
    draw_circle(grid, 38, 18, 4, C['CREAM_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 32. STRAWBERRY SHORTCAKE (prod_food_0032)
def draw_strawberry_shortcake() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
        'SPONGE_GLD':hex_to_rgba("#FDE047"),
        'SPONGE_CRM':hex_to_rgba("#FEF9C3"),
        'CREAM_WHT': hex_to_rgba("#FFFFFF"),
        'STRAW_RED': hex_to_rgba("#EF4444"),
        'STRAW_DK':  hex_to_rgba("#B91C1C"),
        'STRAW_HI':  hex_to_rgba("#FCA5A5"),
        'LEAF_GRN':  hex_to_rgba("#22C55E"),
    }
    draw_ellipse(grid, 46, 32, 10, 24, C['PLATE_SHD'])
    draw_ellipse(grid, 44, 32, 8, 22, C['PLATE_WHT'])
    # Layer 1: Bottom golden sponge
    draw_rect(grid, 36, 18, 42, 46, C['SPONGE_GLD'])
    # Layer 2: Whipped cream & sliced strawberries filling
    draw_rect(grid, 30, 18, 36, 46, C['CREAM_WHT'])
    for c in [22, 32, 42]: grid[32:35, c:c+3] = C['STRAW_RED']
    # Layer 3: Top sponge
    draw_rect(grid, 24, 18, 30, 46, C['SPONGE_CRM'])
    # Layer 4: Billowing whipped cream frosting crown
    draw_rect(grid, 20, 16, 24, 48, C['CREAM_WHT'])
    # Whole fresh glossy strawberry on top
    draw_triangle(grid, (12, 32), (20, 26), (20, 38), C['STRAW_RED'])
    grid[14:18, 28:32] = C['STRAW_HI']
    grid[18:20, 32:36] = C['STRAW_DK']
    # Strawberry green leaves
    grid[10:13, 31:34] = C['LEAF_GRN']
    apply_outline(grid, C['OUT'])
    return grid

# 33. APPLE PIE (prod_food_0033)
def draw_apple_pie() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'WALL_CREAM':hex_to_rgba("#FFFBEB"),
        'TABLE_OAK': hex_to_rgba("#78350F"),
        'DISH_SLT':  hex_to_rgba("#64748B"),
        'DISH_SILV': hex_to_rgba("#CBD5E1"),
        'CRUST_HI':  hex_to_rgba("#FEF08A"),
        'CRUST_GLD': hex_to_rgba("#F59E0B"),
        'CRUST_D':   hex_to_rgba("#B45309"),
        'APPLE_AMB': hex_to_rgba("#D97706"),
        'SUGAR_WHT': hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['WALL_CREAM'])
    draw_rect(grid, 47, 0, 63, 63, C['TABLE_OAK'])
    # Pie baking tin dish
    draw_ellipse(grid, 42, 32, 14, 26, C['DISH_SLT'])
    draw_ellipse(grid, 40, 32, 12, 24, C['DISH_SILV'])
    # Golden lattice woven pie crust
    draw_ellipse(grid, 34, 32, 10, 21, C['CRUST_GLD'])
    # Bubbling caramelized spiced apple filling visible in gaps
    grid[30:38, 18:46] = np.where(grid[30:38, 18:46] == C['CRUST_GLD'], C['APPLE_AMB'], grid[30:38, 18:46])
    # Interlaced diagonal pastry lattice strips
    for c in range(16, 48, 8):
        draw_line(grid, 26, c, 40, c+8, C['CRUST_HI'], 2)
        draw_line(grid, 26, c+8, 40, c, C['CRUST_GLD'], 2)
    # Crimped fluted pie edge
    for ang in range(0, 360, 20):
        rad = np.radians(ang)
        re = int(34 + np.sin(rad) * 10)
        ce = int(32 + np.cos(rad) * 21)
        grid[re, ce] = C['CRUST_D']
    # Sugar crystals dusting
    for (sr, sc) in [(30, 24), (32, 36), (36, 28), (28, 38)]: grid[sr, sc] = C['SUGAR_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 34. CHERRY TART (prod_food_0034)
def draw_cherry_tart() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A10"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'CRUST_HI':  hex_to_rgba("#FEF9C3"),
        'CRUST_GLD': hex_to_rgba("#FACC15"),
        'CRUST_D':   hex_to_rgba("#D97706"),
        'CUSTARD_Y': hex_to_rgba("#FEF08A"),
        'CHERRY_DK': hex_to_rgba("#4C0519"),
        'CHERRY_RED':hex_to_rgba("#9F1239"),
        'CHERRY_HI': hex_to_rgba("#FDA4AF"),
        'GLAZE_SHN': hex_to_rgba("#FFFFFF"),
        'STEM_GRN':  hex_to_rgba("#15803D"),
    }
    draw_ellipse(grid, 44, 32, 10, 24, C['PLATE_WHT'])
    # Fluted sweet pastry shell crust
    draw_ellipse(grid, 40, 32, 8, 20, C['CRUST_D'])
    draw_ellipse(grid, 38, 32, 6, 18, C['CRUST_GLD'])
    grid[38:40, 16:48] = C['CRUST_HI']
    # Vanilla custard cream bed
    draw_ellipse(grid, 36, 32, 5, 15, C['CUSTARD_Y'])
    # Glossy whole red cherries piled in center
    cherries = [(32, 26), (32, 38), (34, 32), (28, 30), (28, 36)]
    for (cr, cc) in cherries:
        draw_circle(grid, cr, cc, 4, C['CHERRY_DK'])
        draw_circle(grid, cr, cc, 3, C['CHERRY_RED'])
        grid[cr-1, cc-1] = C['CHERRY_HI']
        grid[cr-1, cc] = C['GLAZE_SHN']
    # Green cherry stems
    draw_line(grid, 26, 30, 18, 32, C['STEM_GRN'], 1)
    draw_line(grid, 26, 36, 18, 32, C['STEM_GRN'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 35. MACARON TOWER (prod_food_0035)
def draw_macaron_tower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A18"),
        'STAND_SLV': hex_to_rgba("#CBD5E1"),
        'STAND_D':   hex_to_rgba("#94A3B8"),
        'PINK_M':    hex_to_rgba("#F472B6"),
        'PINK_L':    hex_to_rgba("#FCE7F3"),
        'PIST_M':    hex_to_rgba("#86EFAC"),
        'PIST_L':    hex_to_rgba("#DCFCE7"),
        'PURP_M':    hex_to_rgba("#C084FC"),
        'PURP_L':    hex_to_rgba("#F3E8FF"),
        'YEL_M':     hex_to_rgba("#FDE047"),
        'CREAM_WHT': hex_to_rgba("#FFFFFF"),
    }
    # Silver tiered dessert pedestal
    draw_ellipse(grid, 54, 32, 6, 22, C['STAND_SLV'])
    draw_rect(grid, 50, 30, 54, 34, C['STAND_D'])
    # Stacked tower of pastel macarons
    # Tier 1 (bottom yellow)
    draw_ellipse(grid, 46, 32, 4, 14, C['YEL_M'])
    grid[45, 20:44] = C['CREAM_WHT']
    # Tier 2 (pistachio green)
    draw_ellipse(grid, 38, 32, 4, 12, C['PIST_M'])
    grid[37, 22:42] = C['PIST_L']
    grid[38, 22:42] = C['CREAM_WHT']
    # Tier 3 (lavender purple)
    draw_ellipse(grid, 30, 32, 4, 10, C['PURP_M'])
    grid[29, 24:40] = C['PURP_L']
    grid[30, 24:40] = C['CREAM_WHT']
    # Tier 4 (strawberry pink on top)
    draw_ellipse(grid, 22, 32, 4, 8, C['PINK_M'])
    grid[21, 26:38] = C['PINK_L']
    grid[22, 26:38] = C['CREAM_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 36. CHOCOLATE DONUT (prod_food_0036)
def draw_chocolate_donut() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'DOUGH_HI':  hex_to_rgba("#FEF08A"),
        'DOUGH_GLD': hex_to_rgba("#F59E0B"),
        'DOUGH_D':   hex_to_rgba("#D97706"),
        'FROST_DK':  hex_to_rgba("#2E1004"),
        'FROST_M':   hex_to_rgba("#451A03"),
        'FROST_HI':  hex_to_rgba("#78350F"),
        'SPRINK_RED':hex_to_rgba("#EF4444"),
        'SPRINK_BLU':hex_to_rgba("#3B82F6"),
        'SPRINK_WHT':hex_to_rgba("#FFFFFF"),
        'SPRINK_YEL':hex_to_rgba("#FACC15"),
        'PAPER_BLU': hex_to_rgba("#BAE6FD"),
    }
    # Napkin
    draw_rect(grid, 46, 8, 58, 56, C['PAPER_BLU'])
    # Golden fried yeast donut ring
    draw_circle(grid, 32, 32, 20, C['DOUGH_D'])
    draw_circle(grid, 32, 32, 17, C['DOUGH_GLD'])
    grid[18:24, 18:46] = C['DOUGH_HI']
    # Rich chocolate frosting glaze with dripping edges
    draw_circle(grid, 32, 32, 15, C['FROST_M'])
    grid[22:34, 22:42] = C['FROST_HI']
    # Hollow center hole
    draw_circle(grid, 32, 32, 6, C['OUT'])
    # Multi-colored candy rainbow sprinkles
    sprinkles = [
        (24, 24, C['SPRINK_RED']), (26, 38, C['SPRINK_BLU']),
        (38, 22, C['SPRINK_YEL']), (36, 42, C['SPRINK_WHT']),
        (22, 32, C['SPRINK_BLU']), (42, 32, C['SPRINK_RED']),
        (32, 20, C['SPRINK_WHT']), (32, 44, C['SPRINK_YEL'])
    ]
    for (sr, sc, col) in sprinkles: grid[sr:sr+2, sc:sc+2] = col
    apply_outline(grid, C['OUT'])
    return grid

# 37. MOCHI TRIO (prod_food_0037)
def draw_mochi_trio() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'LEAF_BAMB': hex_to_rgba("#15803D"),
        'LEAF_LGT':  hex_to_rgba("#4ADE80"),
        'M1_PINK':   hex_to_rgba("#F472B6"),
        'M1_HI':     hex_to_rgba("#FCE7F3"),
        'M2_WHT':    hex_to_rgba("#FFFFFF"),
        'M2_SHD':    hex_to_rgba("#E2E8F0"),
        'M3_GRN':    hex_to_rgba("#86EFAC"),
        'M3_HI':     hex_to_rgba("#DCFCE7"),
        'POWDER':    hex_to_rgba("#F8FAFC"),
    }
    # Bamboo leaf serving presentation
    draw_ellipse(grid, 44, 32, 8, 26, C['LEAF_BAMB'])
    grid[43, 10:54] = C['LEAF_LGT']
    # Mochi 1 (Pink / Sakura)
    draw_circle(grid, 34, 18, 9, C['M1_PINK'])
    draw_circle(grid, 32, 17, 6, C['M1_HI'])
    # Mochi 2 (White / Vanilla)
    draw_circle(grid, 32, 32, 9, C['M2_SHD'])
    draw_circle(grid, 30, 31, 6, C['M2_WHT'])
    # Mochi 3 (Green / Matcha)
    draw_circle(grid, 34, 46, 9, C['M3_GRN'])
    draw_circle(grid, 32, 45, 6, C['M3_HI'])
    # Potato starch dusting on top
    grid[28, 18] = C['POWDER']
    grid[26, 32] = C['POWDER']
    grid[28, 46] = C['POWDER']
    apply_outline(grid, C['OUT'])
    return grid

# 38. WAFFLE WITH BERRIES (prod_food_0038)
def draw_waffle_with_berries() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
        'WAFFLE_HI': hex_to_rgba("#FEF08A"),
        'WAFFLE_GLD':hex_to_rgba("#F59E0B"),
        'WAFFLE_D':  hex_to_rgba("#B45309"),
        'SYRUP_AMB': hex_to_rgba("#D97706"),
        'BERRY_BLU': hex_to_rgba("#2563EB"),
        'BERRY_RED': hex_to_rgba("#EF4444"),
        'BUTTER_YEL':hex_to_rgba("#FACC15"),
    }
    draw_ellipse(grid, 42, 32, 14, 26, C['PLATE_SHD'])
    draw_ellipse(grid, 40, 32, 12, 24, C['PLATE_WHT'])
    # Golden Belgian waffle square
    draw_rect(grid, 22, 16, 44, 48, C['WAFFLE_GLD'])
    grid[22:26, 16:48] = C['WAFFLE_HI']
    # Grid pocket depressions
    for r in range(24, 44, 6):
        for c in range(18, 46, 7):
            draw_rect(grid, r, c, r+4, c+5, C['WAFFLE_D'])
            grid[r+1, c+1:c+4] = C['SYRUP_AMB']
    # Melting pat of butter
    draw_rect(grid, 28, 30, 32, 34, C['BUTTER_YEL'])
    # Fresh blueberries & strawberries
    draw_circle(grid, 24, 22, 3, C['BERRY_BLU'])
    draw_circle(grid, 38, 42, 3, C['BERRY_BLU'])
    draw_circle(grid, 36, 20, 4, C['BERRY_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 39. CREPE WITH NUTELLA (prod_food_0039)
def draw_crepe_with_nutella() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'WALL_CAFE': hex_to_rgba("#F0FDF4"),
        'TABLE_MARB':hex_to_rgba("#E2E8F0"),
        'PLATE_WHT': hex_to_rgba("#F8FAFC"),
        'PLATE_SHD': hex_to_rgba("#CBD5E1"),
        'CREPE_HI':  hex_to_rgba("#FEF9C3"),
        'CREPE_GLD': hex_to_rgba("#FDE68A"),
        'CREPE_D':   hex_to_rgba("#F59E0B"),
        'NUTELLA_DK':hex_to_rgba("#2E1004"),
        'NUTELLA_M': hex_to_rgba("#451A03"),
        'BANANA_CRM':hex_to_rgba("#FEF08A"),
        'SUGAR_WHT': hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['WALL_CAFE'])
    draw_rect(grid, 47, 0, 63, 63, C['TABLE_MARB'])
    draw_ellipse(grid, 42, 32, 14, 26, C['PLATE_SHD'])
    draw_ellipse(grid, 40, 32, 12, 24, C['PLATE_WHT'])
    # Folded triangular French crêpe
    draw_triangle(grid, (22, 32), (44, 14), (44, 50), C['CREPE_GLD'])
    grid[24:34, 24:40] = C['CREPE_HI']
    grid[38:44, 16:48] = C['CREPE_D']
    # Drizzled warm Nutella hazelnut chocolate sauce
    for c in range(20, 46, 5):
        draw_line(grid, 28, c, 38, c+2, C['NUTELLA_M'], 2)
        grid[32, c+1] = C['NUTELLA_DK']
    # Sliced banana coins
    draw_circle(grid, 36, 20, 3, C['BANANA_CRM'])
    draw_circle(grid, 40, 44, 3, C['BANANA_CRM'])
    # Powdered sugar dusting
    grid[25, 30] = C['SUGAR_WHT']
    grid[30, 36] = C['SUGAR_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 40. POPCORN BUCKET (prod_food_0040)
def draw_popcorn_bucket() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BUCKET_WHT':hex_to_rgba("#FFFFFF"),
        'BUCKET_RED':hex_to_rgba("#EF4444"),
        'BUCKET_DK': hex_to_rgba("#B91C1C"),
        'CORN_WHT':  hex_to_rgba("#FFFBEB"),
        'CORN_YEL':  hex_to_rgba("#FEF08A"),
        'BUTTER_GLD':hex_to_rgba("#FACC15"),
        'SHADOW':    hex_to_rgba("#334155"),
        'KERNEL_BRN':hex_to_rgba("#78350F"),
    }
    # Surface shadow
    draw_ellipse(grid, 56, 32, 4, 18, C['SHADOW'])
    # Striped cinema popcorn bucket
    draw_rect(grid, 26, 18, 54, 46, C['BUCKET_WHT'])
    grid[48:54, 18:46] = C['BUCKET_DK']
    # Vertical red stripes
    for c in [22, 30, 38]: grid[26:54, c:c+4] = C['BUCKET_RED']
    # Overflowing puffy popped popcorn mound
    draw_ellipse(grid, 22, 32, 10, 16, C['CORN_WHT'])
    for r in range(14, 26, 3):
        for c in range(20, 44, 4):
            draw_circle(grid, r, c, 3, C['CORN_YEL'])
            if (r + c) % 3 == 0: grid[r, c] = C['BUTTER_GLD']
            elif (r + c) % 5 == 0: grid[r, c] = C['KERNEL_BRN']
    apply_outline(grid, C['OUT'])
    return grid

# 41. COTTON CANDY (prod_food_0041)
def draw_cotton_candy() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E0B2B"),
        'CONE_WHT':  hex_to_rgba("#FFFFFF"),
        'CONE_SHD':  hex_to_rgba("#CBD5E1"),
        'CANDY_PNK': hex_to_rgba("#F472B6"),
        'CANDY_P_HI':hex_to_rgba("#FCE7F3"),
        'CANDY_BLU': hex_to_rgba("#60A5FA"),
        'CANDY_B_HI':hex_to_rgba("#DBEAFE"),
        'CANDY_PUR': hex_to_rgba("#C084FC"),
        'SPARKLE':   hex_to_rgba("#FFFFFF"),
    }
    # White paper cone handle
    draw_triangle(grid, (58, 32), (38, 28), (38, 36), C['CONE_SHD'])
    grid[40:54, 30:34] = C['CONE_WHT']
    # Gigantic swirling pastel cloud of spun sugar
    draw_circle(grid, 24, 32, 18, C['CANDY_PUR'])
    draw_circle(grid, 20, 26, 12, C['CANDY_PNK'])
    grid[14:22, 22:30] = C['CANDY_P_HI']
    draw_circle(grid, 26, 38, 12, C['CANDY_BLU'])
    grid[22:28, 34:42] = C['CANDY_B_HI']
    # Sparkle stars
    grid[12, 34] = C['SPARKLE']
    grid[28, 18] = C['SPARKLE']
    apply_outline(grid, C['OUT'])
    return grid

# 42. BUBBLE WAFFLE (prod_food_0042)
def draw_bubble_waffle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'CONE_RED':  hex_to_rgba("#DC2626"),
        'CONE_WHT':  hex_to_rgba("#FFFFFF"),
        'EGG_HI':    hex_to_rgba("#FEF08A"),
        'EGG_GLD':   hex_to_rgba("#FACC15"),
        'EGG_D':     hex_to_rgba("#D97706"),
        'ICE_CRM':   hex_to_rgba("#F472B6"),
        'ICE_HI':    hex_to_rgba("#FCE7F3"),
        'POCKY_DK':  hex_to_rgba("#451A03"),
        'SPRINKLE':  hex_to_rgba("#38BDF8"),
    }
    # Paper serving sleeve
    draw_triangle(grid, (58, 32), (38, 20), (38, 44), C['CONE_RED'])
    grid[42:52, 28:36] = C['CONE_WHT']
    # Spherical egg bubble waffle wrap
    draw_ellipse(grid, 30, 32, 14, 18, C['EGG_D'])
    for r in range(20, 38, 5):
        for c in range(20, 44, 6):
            draw_circle(grid, r, c, 3, C['EGG_GLD'])
            grid[r-1, c] = C['EGG_HI']
    # Scoop of strawberry ice cream inside
    draw_circle(grid, 18, 32, 8, C['ICE_CRM'])
    grid[14:18, 30:34] = C['ICE_HI']
    # Chocolate pocky stick sticking out
    draw_line(grid, 8, 42, 22, 34, C['POCKY_DK'], 2)
    grid[16, 30] = C['SPRINKLE']
    apply_outline(grid, C['OUT'])
    return grid

# 43. MILKSHAKE GLASS (prod_food_0043)
def draw_milkshake_glass() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A18"),
        'GLASS_WHT': hex_to_rgba("#F8FAFC"),
        'GLASS_CYAN':hex_to_rgba("#BAE6FD"),
        'SHAKE_PNK': hex_to_rgba("#F472B6"),
        'SHAKE_HI':  hex_to_rgba("#FCE7F3"),
        'CREAM_WHT': hex_to_rgba("#FFFFFF"),
        'CHERRY_RED':hex_to_rgba("#DC2626"),
        'STRAW_RED': hex_to_rgba("#EF4444"),
        'STRAW_WHT': hex_to_rgba("#FFFFFF"),
        'TABLE_BLU': hex_to_rgba("#0284C7"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['TABLE_BLU'])
    # Fluted soda fountain glass
    draw_rect(grid, 28, 22, 48, 42, C['GLASS_CYAN'])
    draw_rect(grid, 48, 26, 54, 38, C['GLASS_WHT'])
    # Thick strawberry milkshake filling
    draw_rect(grid, 30, 24, 46, 40, C['SHAKE_PNK'])
    grid[32:44, 26:30] = C['SHAKE_HI']
    # Tower of whipped cream
    draw_ellipse(grid, 22, 32, 6, 9, C['CREAM_WHT'])
    # Maraschino cherry on top
    draw_circle(grid, 16, 32, 4, C['CHERRY_RED'])
    # Striped bendy straw
    draw_line(grid, 8, 44, 30, 36, C['STRAW_WHT'], 2)
    for i in range(10, 28, 4): grid[i, 42 - int((i-10)*0.5)] = C['STRAW_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 44. HOT COCOA MUG (prod_food_0044)
def draw_hot_cocoa_mug() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'MUG_RED':   hex_to_rgba("#DC2626"),
        'MUG_HI':    hex_to_rgba("#F87171"),
        'MUG_DK':    hex_to_rgba("#991B1B"),
        'COCOA_DK':  hex_to_rgba("#451A03"),
        'COCOA_M':   hex_to_rgba("#78350F"),
        'MALLOW_WHT':hex_to_rgba("#FFFFFF"),
        'MALLOW_CRM':hex_to_rgba("#FEF9C3"),
        'STEAM_PUFF':hex_to_rgba("#E2E8F0"),
        'TABLE_WOOD':hex_to_rgba("#B45309"),
    }
    draw_rect(grid, 52, 0, 63, 63, C['TABLE_WOOD'])
    # Cozy ceramic coffee mug
    draw_rect(grid, 26, 18, 50, 44, C['MUG_RED'])
    grid[26:30, 18:44] = C['MUG_HI']
    grid[44:50, 18:44] = C['MUG_DK']
    # Mug handle
    draw_ring(grid, 38, 46, 6, 2, C['MUG_RED'])
    # Rich dark hot chocolate liquid
    draw_ellipse(grid, 26, 31, 4, 11, C['COCOA_DK'])
    grid[26, 24:38] = C['COCOA_M']
    # Floating miniature marshmallows
    draw_circle(grid, 25, 26, 2, C['MALLOW_WHT'])
    draw_circle(grid, 26, 33, 2, C['MALLOW_WHT'])
    draw_circle(grid, 25, 38, 2, C['MALLOW_CRM'])
    # Steam curls
    draw_line(grid, 18, 28, 12, 26, C['STEAM_PUFF'], 2)
    draw_line(grid, 20, 36, 14, 38, C['STEAM_PUFF'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 45. ESPRESSO CUP (prod_food_0045)
def draw_espresso_cup() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'CUP_WHT':   hex_to_rgba("#FFFFFF"),
        'CUP_SHD':   hex_to_rgba("#CBD5E1"),
        'SAUCER_WHT':hex_to_rgba("#F8FAFC"),
        'SAUCER_SHD':hex_to_rgba("#94A3B8"),
        'ESPRESSO':  hex_to_rgba("#1C0A00"),
        'CREMA_GLD': hex_to_rgba("#D97706"),
        'CREMA_HI':  hex_to_rgba("#FBBF24"),
        'BEAN_DK':   hex_to_rgba("#451A03"),
        'TABLE_DK':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 52, 0, 63, 63, C['TABLE_DK'])
    # Porcelain saucer
    draw_ellipse(grid, 48, 32, 5, 22, C['SAUCER_SHD'])
    draw_ellipse(grid, 46, 32, 4, 20, C['SAUCER_WHT'])
    # Petite demitasse espresso cup
    draw_rect(grid, 32, 22, 46, 42, C['CUP_WHT'])
    grid[38:46, 22:42] = C['CUP_SHD']
    draw_ring(grid, 38, 44, 4, 2, C['CUP_WHT'])
    # Golden hazelnut crema top
    draw_ellipse(grid, 32, 32, 3, 9, C['CREMA_GLD'])
    grid[32, 28:36] = C['CREMA_HI']
    grid[33, 31:33] = C['ESPRESSO']
    # Roasted coffee bean beside saucer
    draw_ellipse(grid, 50, 16, 2, 4, C['BEAN_DK'])
    grid[50, 16] = C['ESPRESSO']
    apply_outline(grid, C['OUT'])
    return grid

# 46. ORANGE JUICE (prod_food_0046)
def draw_orange_juice() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'GLASS_WHT': hex_to_rgba("#F8FAFC"),
        'GLASS_CYAN':hex_to_rgba("#BAE6FD"),
        'JUICE_HI':  hex_to_rgba("#FDBA74"),
        'JUICE_ORG': hex_to_rgba("#FB923C"),
        'JUICE_D':   hex_to_rgba("#EA580C"),
        'ICE_WHT':   hex_to_rgba("#FFFFFF"),
        'ORANGE_YEL':hex_to_rgba("#FACC15"),
        'STRAW_GRN': hex_to_rgba("#22C55E"),
        'TABLE_BLU': hex_to_rgba("#0284C7"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['TABLE_BLU'])
    # Tall tumbler glass
    draw_rect(grid, 22, 22, 52, 42, C['GLASS_CYAN'])
    # Chilled fresh orange juice
    draw_rect(grid, 26, 24, 50, 40, C['JUICE_ORG'])
    grid[26:34, 24:40] = C['JUICE_HI']
    grid[44:50, 24:40] = C['JUICE_D']
    # Floating ice cubes
    draw_rect(grid, 28, 26, 34, 32, C['ICE_WHT'])
    draw_rect(grid, 34, 32, 40, 38, C['ICE_WHT'])
    # Orange slice wheel on glass rim
    draw_circle(grid, 20, 20, 6, C['JUICE_D'])
    draw_circle(grid, 20, 20, 4, C['ORANGE_YEL'])
    # Green drinking straw
    draw_line(grid, 10, 34, 46, 34, C['STRAW_GRN'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 47. GREEN SMOOTHIE (prod_food_0047)
def draw_green_smoothie() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'WALL_KITCH':hex_to_rgba("#FEFCE8"),
        'GLASS_BLU': hex_to_rgba("#BAE6FD"),
        'SMOOTH_HI': hex_to_rgba("#86EFAC"),
        'SMOOTH_M':  hex_to_rgba("#22C55E"),
        'SMOOTH_D':  hex_to_rgba("#15803D"),
        'KIWI_GRN':  hex_to_rgba("#4ADE80"),
        'SEED_BLK':  hex_to_rgba("#18181B"),
        'STRAW_YEL': hex_to_rgba("#FACC15"),
        'TABLE':     hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 0, 0, 53, 63, C['WALL_KITCH'])
    draw_rect(grid, 54, 0, 63, 63, C['TABLE'])
    # Glass jar / tumbler
    draw_rect(grid, 22, 22, 52, 42, C['GLASS_BLU'])
    # Vibrant green kale/spinach/kiwi smoothie
    draw_rect(grid, 26, 24, 50, 40, C['SMOOTH_M'])
    grid[26:34, 24:40] = C['SMOOTH_HI']
    grid[42:50, 24:40] = C['SMOOTH_D']
    # Sliced kiwi wheel on rim
    draw_circle(grid, 20, 20, 6, C['SMOOTH_D'])
    draw_circle(grid, 20, 20, 4, C['KIWI_GRN'])
    grid[19:22, 19:22] = C['SEED_BLK']
    # Yellow straw
    draw_line(grid, 8, 32, 46, 36, C['STRAW_YEL'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 48. WATERMELON SLICE (prod_food_0048)
def draw_watermelon_slice() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'RIND_DK':   hex_to_rgba("#14532D"),
        'RIND_M':    hex_to_rgba("#16A34A"),
        'RIND_LGT':  hex_to_rgba("#86EFAC"),
        'FLESH_HI':  hex_to_rgba("#FCA5A5"),
        'FLESH_RED': hex_to_rgba("#EF4444"),
        'FLESH_D':   hex_to_rgba("#DC2626"),
        'SEED_BLK':  hex_to_rgba("#09090B"),
        'JUICE_DROP':hex_to_rgba("#F87171"),
        'BG_SKY':    hex_to_rgba("#E0F2FE"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_SKY'])
    # Green curved rind arc
    draw_ellipse(grid, 34, 32, 18, 26, C['RIND_DK'])
    draw_ellipse(grid, 32, 32, 16, 24, C['RIND_M'])
    draw_ellipse(grid, 30, 32, 14, 22, C['RIND_LGT'])
    # Juicy sweet red triangular flesh
    draw_ellipse(grid, 28, 32, 12, 20, C['FLESH_RED'])
    grid[22:28, 20:44] = C['FLESH_HI']
    grid[30:36, 18:46] = C['FLESH_D']
    # Teardrop black watermelon seeds
    seeds = [(26, 26), (28, 38), (32, 24), (34, 34), (30, 30), (32, 40)]
    for (sr, sc) in seeds: grid[sr, sc] = C['SEED_BLK']
    # Dripping sweet juice droplets
    grid[48, 32] = C['JUICE_DROP']
    grid[52, 32] = C['JUICE_DROP']
    apply_outline(grid, C['OUT'])
    return grid

# 49. PINEAPPLE CROWN (prod_food_0049)
def draw_pineapple_crown() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'LEAF_WALL': hex_to_rgba("#065F46"),
        'CROWN_DK':  hex_to_rgba("#14532D"),
        'CROWN_M':   hex_to_rgba("#15803D"),
        'CROWN_L':   hex_to_rgba("#4ADE80"),
        'BODY_HI':   hex_to_rgba("#FEF08A"),
        'BODY_YEL':  hex_to_rgba("#FACC15"),
        'BODY_GLD':  hex_to_rgba("#EAB308"),
        'BODY_AMB':  hex_to_rgba("#D97706"),
        'SCALE_BRN': hex_to_rgba("#78350F"),
        'TABLE':     hex_to_rgba("#451A03"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['LEAF_WALL'])
    draw_rect(grid, 49, 0, 63, 63, C['TABLE'])
    # Spiky tropical green leaf crown on top
    for ang in range(-60, 70, 20):
        rad = np.radians(ang)
        rt = int(12 - np.cos(rad) * 10)
        ct = int(32 + np.sin(rad) * 14)
        draw_line(grid, 22, 32, rt, ct, C['CROWN_M'], 3)
        grid[rt, ct] = C['CROWN_L']
    # Golden pineapple barrel body
    draw_ellipse(grid, 38, 32, 16, 12, C['BODY_GLD'])
    grid[26:38, 24:40] = C['BODY_YEL']
    grid[28:34, 26:36] = C['BODY_HI']
    grid[44:52, 22:42] = C['BODY_AMB']
    # Diamond diamond scale eyes
    for r in range(28, 50, 5):
        for c in range(24, 42, 5):
            grid[r, c] = C['SCALE_BRN']
    apply_outline(grid, C['OUT'])
    return grid

# 50. FRESH STRAWBERRY (prod_food_0050)
def draw_fresh_strawberry() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A0A"),
        'BERRY_DK':  hex_to_rgba("#881337"),
        'BERRY_RED': hex_to_rgba("#E11D48"),
        'BERRY_LGT': hex_to_rgba("#FB7185"),
        'BERRY_HI':  hex_to_rgba("#FDA4AF"),
        'SEED_YEL':  hex_to_rgba("#FEF08A"),
        'SEED_GLD':  hex_to_rgba("#EAB308"),
        'CALYX_DK':  hex_to_rgba("#14532D"),
        'CALYX_LGT': hex_to_rgba("#4ADE80"),
        'STEM_GRN':  hex_to_rgba("#16A34A"),
    }
    # Heart-shaped plump ripe strawberry
    draw_triangle(grid, (52, 32), (24, 16), (24, 48), C['BERRY_RED'])
    draw_ellipse(grid, 26, 32, 10, 16, C['BERRY_RED'])
    grid[24:40, 20:34] = C['BERRY_LGT']
    grid[26:34, 22:30] = C['BERRY_HI']
    grid[38:50, 32:44] = C['BERRY_DK']
    # Embedded yellow/gold achene seeds
    for r in range(24, 48, 5):
        for c in range(20, 44, 5):
            if (r - 28)**2 + (c - 32)**2 <= 180:
                grid[r, c] = C['SEED_YEL']
                grid[r+1, c] = C['SEED_GLD']
    # Green leafy star calyx on stem
    for ang in range(0, 360, 60):
        rad = np.radians(ang)
        rt = int(18 + np.sin(rad) * 8)
        ct = int(32 + np.cos(rad) * 10)
        draw_line(grid, 18, 32, rt, ct, C['CALYX_DK'], 2)
        grid[rt, ct] = C['CALYX_LGT']
    draw_line(grid, 18, 32, 8, 32, C['STEM_GRN'], 3)
    apply_outline(grid, C['OUT'])
    return grid

FOOD_B2_ARTWORKS = [
    ("prod_food_0011", "French Baguette",          "food", draw_french_baguette),
    ("prod_food_0012", "Pretzel Knot",             "food", draw_pretzel_knot),
    ("prod_food_0013", "Cheese Wedge",             "food", draw_cheese_wedge),
    ("prod_food_0014", "Fried Egg & Bacon",        "food", draw_fried_egg_bacon),
    ("prod_food_0015", "Hot Dog",                  "food", draw_hot_dog),
    ("prod_food_0016", "French Taco",              "food", draw_french_taco),
    ("prod_food_0017", "Dim Sum Bao",              "food", draw_dim_sum_bao),
    ("prod_food_0018", "Dumplings Gyoza",          "food", draw_dumplings_gyoza),
    ("prod_food_0019", "Burrito Bowl",             "food", draw_burrito_bowl),
    ("prod_food_0020", "Nachos Supreme",           "food", draw_nachos_supreme),
    ("prod_food_0021", "California Roll",          "food", draw_california_roll),
    ("prod_food_0022", "Nigiri Tuna",              "food", draw_nigiri_tuna),
    ("prod_food_0023", "Tempura Shrimp",           "food", draw_tempura_shrimp),
    ("prod_food_0024", "Beef Steak",               "food", draw_beef_steak),
    ("prod_food_0025", "BBQ Ribs",                 "food", draw_bbq_ribs),
    ("prod_food_0026", "Roasted Chicken",          "food", draw_roasted_chicken),
    ("prod_food_0027", "Bowl of Pho",              "food", draw_bowl_of_pho),
    ("prod_food_0028", "Spaghetti Bolognese",      "food", draw_spaghetti_bolognese),
    ("prod_food_0029", "Lasagna Slice",            "food", draw_lasagna_slice),
    ("prod_food_0030", "Pepperoni Calzone",        "food", draw_pepperoni_calzone),
    ("prod_food_0031", "Chocolate Cake",           "food", draw_chocolate_cake),
    ("prod_food_0032", "Strawberry Shortcake",     "food", draw_strawberry_shortcake),
    ("prod_food_0033", "Apple Pie",                "food", draw_apple_pie),
    ("prod_food_0034", "Cherry Tart",              "food", draw_cherry_tart),
    ("prod_food_0035", "Macaron Tower",            "food", draw_macaron_tower),
    ("prod_food_0036", "Chocolate Donut",          "food", draw_chocolate_donut),
    ("prod_food_0037", "Mochi Trio",               "food", draw_mochi_trio),
    ("prod_food_0038", "Waffle with Berries",      "food", draw_waffle_with_berries),
    ("prod_food_0039", "Crepe with Nutella",       "food", draw_crepe_with_nutella),
    ("prod_food_0040", "Popcorn Bucket",           "food", draw_popcorn_bucket),
    ("prod_food_0041", "Cotton Candy",             "food", draw_cotton_candy),
    ("prod_food_0042", "Bubble Waffle",            "food", draw_bubble_waffle),
    ("prod_food_0043", "Milkshake Glass",          "food", draw_milkshake_glass),
    ("prod_food_0044", "Hot Cocoa Mug",            "food", draw_hot_cocoa_mug),
    ("prod_food_0045", "Espresso Cup",             "food", draw_espresso_cup),
    ("prod_food_0046", "Orange Juice",             "food", draw_orange_juice),
    ("prod_food_0047", "Green Smoothie",           "food", draw_green_smoothie),
    ("prod_food_0048", "Watermelon Slice",         "food", draw_watermelon_slice),
    ("prod_food_0049", "Pineapple Crown",          "food", draw_pineapple_crown),
    ("prod_food_0050", "Fresh Strawberry",         "food", draw_fresh_strawberry),
]
