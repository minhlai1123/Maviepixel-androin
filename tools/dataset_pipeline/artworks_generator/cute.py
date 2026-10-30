"""
Cute category artwork generators (prod_cute_0001 to prod_cute_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. BOBA MILK TEA (prod_cute_0001)
def draw_boba_tea() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#1C1008"),
        'PEARL':   hex_to_rgba("#291508"),
        'PEARL_H': hex_to_rgba("#673A16"),
        'CREAM':   hex_to_rgba("#FFF7ED"),
        'TEA_L':   hex_to_rgba("#F5D0A9"),
        'TEA_M':   hex_to_rgba("#DDA15E"),
        'TEA_D':   hex_to_rgba("#BC6C25"),
        'CUP_SHN': hex_to_rgba("#FFFFFF"),
        'STRAW_P': hex_to_rgba("#F472B6"),
        'STRAW_W': hex_to_rgba("#FCE7F3"),
        'LID_BL':  hex_to_rgba("#BAE6FD"),
        'LID_DK':  hex_to_rgba("#38BDF8"),
        'BLUSH':   hex_to_rgba("#FB7185"),
        'HEART':   hex_to_rgba("#F43F5E")
    }
    for r in range(4, 25):
        c_center = 42 - int((24 - r) * 0.4)
        for dc in [-2, -1, 0, 1]:
            c = c_center + dc
            grid[r, c] = C['STRAW_P'] if (r // 3) % 2 == 0 else C['STRAW_W']

    for r in range(14, 26):
        for c in range(12, 52):
            dr = (r - 24) / 10.0
            dc = (c - 32) / 19.0
            if dr <= 0 and dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['LID_DK'] if (dr < -0.7 or abs(dc) > 0.8) else C['LID_BL']

    for c in range(10, 54):
        grid[24, c] = C['LID_DK']
        grid[25, c] = C['LID_BL']

    for r in range(26, 57):
        t = (r - 26) / 30.0
        hw = int(18 - t * 6)
        for c in range(32 - hw, 32 + hw + 1):
            if r <= 30: grid[r, c] = C['CREAM']
            elif r <= 40: grid[r, c] = C['TEA_L']
            elif r <= 48: grid[r, c] = C['TEA_M']
            else: grid[r, c] = C['TEA_D']

    pearl_centers = [(51, 25), (51, 31), (51, 37), (53, 22), (54, 28), (54, 34), (53, 40), (48, 28), (48, 35)]
    for pr, pc in pearl_centers:
        for dr in range(-2, 3):
            for dc in range(-2, 3):
                if dr*dr + dc*dc <= 5: grid[pr+dr, pc+dc] = C['PEARL']
        grid[pr-1, pc-1] = C['PEARL_H']

    grid[36:38, 27] = C['OUT']
    grid[36:38, 37] = C['OUT']
    grid[38, 31:34] = C['OUT']
    grid[39, 32] = C['OUT']
    for dr in range(2):
        for dc in range(2):
            grid[38+dr, 24+dc] = C['BLUSH']
            grid[38+dr, 39+dc] = C['BLUSH']

    for r in range(28, 54):
        t = (r - 26) / 30.0
        hw = int(18 - t * 6)
        grid[r, 32 - hw + 2] = C['CUP_SHN']

    apply_outline(grid, C['OUT'])
    return grid

# 2. HAPPY AVOCADO (prod_cute_0002)
def draw_happy_avocado() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#142607"),
        'SKIN_DK': hex_to_rgba("#1C380A"),
        'SKIN_M':  hex_to_rgba("#2E5813"),
        'FLESH_D': hex_to_rgba("#65A30D"),
        'FLESH_M': hex_to_rgba("#84CC16"),
        'FLESH_L': hex_to_rgba("#BEF264"),
        'FLESH_CRM':hex_to_rgba("#ECFCCB"),
        'PIT_L':   hex_to_rgba("#A16207"),
        'PIT_M':   hex_to_rgba("#78350F"),
        'PIT_D':   hex_to_rgba("#451A03"),
        'BLUSH':   hex_to_rgba("#FB7185"),
        'WHT':     hex_to_rgba("#FFFFFF")
    }
    # Pear-shaped avocado body
    # Head at (26, 32), rad=14; Bottom at (42, 32), rad=20
    draw_ellipse(grid, 40, 32, 18, 20, C['SKIN_DK'])
    draw_ellipse(grid, 25, 32, 14, 14, C['SKIN_DK'])
    # Flesh gradient
    draw_ellipse(grid, 40, 32, 16, 18, C['FLESH_D'])
    draw_ellipse(grid, 25, 32, 12, 12, C['FLESH_D'])
    draw_ellipse(grid, 38, 32, 14, 16, C['FLESH_M'])
    draw_ellipse(grid, 26, 32, 10, 10, C['FLESH_M'])
    draw_ellipse(grid, 36, 32, 12, 14, C['FLESH_L'])
    draw_ellipse(grid, 27, 32, 8, 8, C['FLESH_CRM'])

    # Round Brown Seed Pit (centered r=40, c=32, rad=10)
    draw_ellipse(grid, 40, 32, 10, 10, C['PIT_D'])
    draw_ellipse(grid, 39, 32, 8, 8, C['PIT_M'])
    draw_ellipse(grid, 37, 30, 4, 4, C['PIT_L'])

    # Chibi smiling face on seed pit
    grid[37, 28] = C['OUT']
    grid[38, 28] = C['OUT']
    grid[37, 36] = C['OUT']
    grid[38, 36] = C['OUT']
    grid[37, 29] = C['WHT']
    grid[37, 37] = C['WHT']
    # W-mouth
    grid[41, 31:34] = C['OUT']
    grid[42, 32] = C['OUT']
    # Pink Blush
    draw_ellipse(grid, 41, 26, 2, 2, C['BLUSH'])
    draw_ellipse(grid, 41, 38, 2, 2, C['BLUSH'])

    apply_outline(grid, C['OUT'])
    return grid

# 3. BABY CHICK (prod_cute_0003)
def draw_baby_chick() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#1C1502"),
        'EGG_W':   hex_to_rgba("#F8FAFC"),
        'EGG_S':   hex_to_rgba("#CBD5E1"),
        'EGG_DOT': hex_to_rgba("#94A3B8"),
        'CHICK_L': hex_to_rgba("#FEF08A"),
        'CHICK_M': hex_to_rgba("#FACC15"),
        'CHICK_D': hex_to_rgba("#EAB308"),
        'BEAK':    hex_to_rgba("#EA580C"),
        'BEAK_L':  hex_to_rgba("#F97316"),
        'EYE':     hex_to_rgba("#0F172A"),
        'BLUSH':   hex_to_rgba("#F43F5E"),
        'WHT':     hex_to_rgba("#FFFFFF"),
        'SHINE':   hex_to_rgba("#FEF9C3")
    }
    # Cracked Eggshell Bottom (r=36..56, c=14..50)
    draw_ellipse(grid, 46, 32, 10, 18, C['EGG_W'])
    grid[48:57, 16:48] = C['EGG_S']
    # Cracked zig-zag rim on eggshell
    for c in range(14, 51):
        rim_r = 38 + (c % 4)
        grid[rim_r, c] = C['EGG_W']

    # Fluffy Round Chick Body & Head (r=16..42, c=18..46)
    draw_ellipse(grid, 28, 32, 13, 14, C['CHICK_M'])
    draw_ellipse(grid, 26, 32, 10, 12, C['CHICK_L'])
    # Fluffy top tuft feather
    grid[14:18, 31:34] = C['CHICK_L']
    grid[13, 32] = C['CHICK_M']

    # Cute little flapping wings on sides
    draw_ellipse(grid, 30, 20, 4, 3, C['CHICK_D'])
    draw_ellipse(grid, 30, 44, 4, 3, C['CHICK_D'])

    # Big shiny black eyes (r=26, c=26 and c=38)
    draw_ellipse(grid, 26, 26, 3, 3, C['EYE'])
    draw_ellipse(grid, 26, 38, 3, 3, C['EYE'])
    grid[25, 26] = C['WHT']
    grid[25, 38] = C['WHT']

    # Rosy Cheeks
    draw_ellipse(grid, 30, 23, 2, 3, C['BLUSH'])
    draw_ellipse(grid, 30, 41, 2, 3, C['BLUSH'])

    # Tiny Orange Beak in center
    draw_rect(grid, 28, 30, 31, 34, C['BEAK'])
    grid[28, 31:33] = C['BEAK_L']

    # Cracked Eggshell Cap on head (r=10..18, c=24..40)
    for c in range(24, 41):
        cap_r = 16 - abs(c - 32) * 0.4
        grid[int(cap_r):19, c] = C['EGG_W']

    apply_outline(grid, C['OUT'])
    return grid

# 4. STRAWBERRY MILK (prod_cute_0004)
def draw_strawberry_milk() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#2B0E17"),
        'CART_W':  hex_to_rgba("#FFFFFF"),
        'CART_P':  hex_to_rgba("#FCE7F3"),
        'CART_M':  hex_to_rgba("#F472B6"),
        'CART_D':  hex_to_rgba("#DB2777"),
        'STRAW_R': hex_to_rgba("#EF4444"),
        'STRAW_W': hex_to_rgba("#FEE2E2"),
        'BERRY_R': hex_to_rgba("#DC2626"),
        'BERRY_G': hex_to_rgba("#16A34A"),
        'BERRY_Y': hex_to_rgba("#FEF08A"),
        'BLUSH':   hex_to_rgba("#FB7185"),
        'EYE':     hex_to_rgba("#1F1318"),
        'SPLASH':  hex_to_rgba("#FBCFE8")
    }
    # Striped Straw sticking out top (r=6..20, c=22..26)
    for r in range(6, 20):
        c = int(24 + (20 - r) * 0.2)
        grid[r, c:c+2] = C['STRAW_R'] if (r // 2) % 2 == 0 else C['STRAW_W']

    # Gabled Milk Carton Gable Roof (r=18..26, c=16..48)
    for r in range(18, 27):
        w = int((r - 18) * 1.5 + 4)
        draw_rect(grid, r, 32 - w, r, 32 + w, C['CART_M'])
        grid[r, 32 - w:32] = C['CART_P']

    # Carton Body (r=26..54, c=18..46)
    draw_rect(grid, 26, 18, 54, 46, C['CART_P'])
    grid[26:55, 18:24] = C['CART_W']
    grid[26:55, 40:47] = C['CART_M']
    grid[50:55, 18:47] = C['CART_D']

    # Cute Strawberry Icon on carton (r=32..42, c=26..38)
    draw_ellipse(grid, 37, 32, 5, 5, C['BERRY_R'])
    # Green leaves atop strawberry
    grid[32, 30:35] = C['BERRY_G']
    grid[31, 32] = C['BERRY_G']
    # Yellow seeds
    grid[36, 30] = C['BERRY_Y']
    grid[38, 34] = C['BERRY_Y']

    # Chibi happy face below icon
    grid[45, 26:28] = C['EYE']
    grid[45, 37:39] = C['EYE']
    grid[47, 31:34] = C['EYE']
    draw_ellipse(grid, 47, 24, 2, 2, C['BLUSH'])
    draw_ellipse(grid, 47, 40, 2, 2, C['BLUSH'])

    apply_outline(grid, C['OUT'])
    return grid

# 5. SLEEPING FOX (prod_cute_0005)
def draw_sleeping_fox() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#1C0F08"),
        'FOX_L':   hex_to_rgba("#FDBA74"),
        'FOX_M':   hex_to_rgba("#EA580C"),
        'FOX_D':   hex_to_rgba("#C2410C"),
        'FOX_DEP': hex_to_rgba("#9A3412"),
        'WHT':     hex_to_rgba("#FFFFFF"),
        'CRM':     hex_to_rgba("#F6EDE0"),
        'SHD_W':   hex_to_rgba("#CBD5E1"),
        'NOSE':    hex_to_rgba("#1E110A"),
        'BLUSH':   hex_to_rgba("#FB7185"),
        'ZZZ':     hex_to_rgba("#93C5FD"),
        'LEAF':    hex_to_rgba("#16A34A"),
        'LEAF_L':  hex_to_rgba("#4ADE80")
    }
    # Fox curled into complete circle (centered at r=34, c=32, radius 18)
    # Body circle
    draw_ellipse(grid, 34, 32, 17, 18, C['FOX_M'])
    draw_ellipse(grid, 32, 30, 14, 15, C['FOX_L'])

    # Curled fluffy tail wrapping around bottom and right
    for deg in range(0, 220, 10):
        rad = np.radians(deg)
        tr = int(34 + np.sin(rad) * 14)
        tc = int(32 + np.cos(rad) * 15)
        draw_ellipse(grid, tr, tc, 5, 5, C['FOX_M'])
    # White tail tip (r=26..34, c=16..22)
    draw_ellipse(grid, 28, 20, 5, 5, C['WHT'])
    grid[30:33, 18:23] = C['CRM']

    # Sleeping Head on left/center (r=26..40, c=24..42)
    draw_ellipse(grid, 33, 34, 8, 9, C['FOX_L'])
    # White cheeks and muzzle
    draw_ellipse(grid, 36, 32, 5, 7, C['CRM'])
    # Ears
    for r in range(18, 28):
        grid[r, 38 + (r - 18)] = C['FOX_DEP']
        grid[r, 30 - (r - 18)] = C['FOX_DEP']
    grid[22:27, 31:34] = C['WHT']

    # Black tip nose & closed smiling sleeping eyes "^ ^"
    grid[36, 27] = C['NOSE']
    grid[33, 30:33] = C['OUT']
    grid[32, 31] = C['OUT']
    grid[33, 36:39] = C['OUT']
    grid[32, 37] = C['OUT']

    # Rosy sleeping blush
    draw_ellipse(grid, 36, 36, 2, 2, C['BLUSH'])

    # Floating "Z z z" bubbles
    for r, c in [(14, 48), (10, 52), (6, 56)]:
        grid[r, c:c+3] = C['ZZZ']
        grid[r+1, c+1] = C['ZZZ']
        grid[r+2, c:c+3] = C['ZZZ']

    apply_outline(grid, C['OUT'])
    return grid

# 6. SLEEPY SLOTH (prod_cute_0006)
def draw_sleepy_sloth() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'VINE_WOD': hex_to_rgba("#78350F"),
        'LEAF_L':   hex_to_rgba("#86EFAC"),
        'LEAF_D':   hex_to_rgba("#15803D"),
        'FUR_L':    hex_to_rgba("#FDE68A"),
        'FUR_M':    hex_to_rgba("#D97706"),
        'FUR_D':    hex_to_rgba("#92400E"),
        'FACE_CRM': hex_to_rgba("#FEF3C7"),
        'EYE_PATCH':hex_to_rgba("#78350F"),
        'EYE_BLK':  hex_to_rgba("#020617"),
        'NOSE_BLK': hex_to_rgba("#020617"),
        'BLUSH':    hex_to_rgba("#F472B6"),
        'CLAW':     hex_to_rgba("#CBD5E1")
    }
    # Horizontal Jungle Vine across top (r=12..18, c=4..60)
    draw_rect(grid, 13, 4, 16, 60, C['VINE_WOD'])
    # Hanging Leaves on vine
    for lr, lc in [(14, 8), (17, 14), (12, 48), (16, 54)]:
        draw_ellipse(grid, lr, lc, 3, 3, C['LEAF_L'])
        grid[lr, lc] = C['LEAF_D']

    # Sloth Body hanging upside down (r=22..46, c=20..44)
    draw_ellipse(grid, 34, 32, 12, 12, C['FUR_M'])
    grid[30:42, 24:40] = C['FUR_L']
    grid[38:46, 22:42] = C['FUR_D']

    # Paws gripping vine above (r=14..24, Left c=16..22, Right c=42..48)
    draw_rect(grid, 16, 17, 24, 21, C['FUR_M'])
    draw_rect(grid, 16, 43, 24, 47, C['FUR_M'])
    # Little white claws hooking over vine
    draw_rect(grid, 12, 17, 15, 21, C['CLAW'])
    draw_rect(grid, 12, 43, 15, 47, C['CLAW'])

    # Cute Round Smiling Sloth Head (r=32..52, c=24..42)
    draw_ellipse(grid, 42, 33, 9, 10, C['FUR_M'])
    draw_ellipse(grid, 43, 33, 6, 8, C['FACE_CRM'])

    # Dark Eye Patches & Happy Closed Eyes
    draw_ellipse(grid, 42, 29, 3, 2, C['EYE_PATCH'])
    draw_ellipse(grid, 42, 37, 3, 2, C['EYE_PATCH'])
    # Curved closed happy eyes
    grid[42, 28:31] = C['EYE_BLK']
    grid[42, 36:39] = C['EYE_BLK']

    # Cute little round nose and smiling mouth
    grid[45, 33] = C['NOSE_BLK']
    grid[47, 32] = C['OUT']
    grid[47, 34] = C['OUT']

    # Sweet rosy cheeks
    draw_ellipse(grid, 45, 27, 2, 2, C['BLUSH'])
    draw_ellipse(grid, 45, 39, 2, 2, C['BLUSH'])

    apply_outline(grid, C['OUT'])
    return grid

# 7. KITTY IN TEACUP (prod_cute_0007)
def draw_kitty_in_teacup() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0612"),
        'SAUCER':   hex_to_rgba("#F1F5F9"),
        'CUP_MINT': hex_to_rgba("#A7F3D0"),
        'CUP_L':    hex_to_rgba("#D1FAE5"),
        'CUP_D':    hex_to_rgba("#34D399"),
        'FLOWER_P': hex_to_rgba("#F472B6"),
        'KITTY_W':  hex_to_rgba("#FFFFFF"),
        'KITTY_CRM':hex_to_rgba("#FEF3C7"),
        'CALICO_OR':hex_to_rgba("#F97316"),
        'CALICO_BK':hex_to_rgba("#334155"),
        'EYE_BLU':  hex_to_rgba("#38BDF8"),
        'EYE_BLK':  hex_to_rgba("#020617"),
        'BLUSH':    hex_to_rgba("#FDA4AF")
    }
    # Saucer at bottom (r=50..60, c=10..54)
    draw_ellipse(grid, 55, 32, 4, 22, C['SAUCER'])
    grid[55:59, 12:53] = C['CUP_L']

    # Pastel Mint Teacup Body (r=32..54, c=14..50)
    for r in range(32, 54):
        t = (r - 32) / 22.0
        hw = int(17 - t * 4)
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['CUP_MINT'])
        grid[r, 32 + hw] = C['CUP_D']
        grid[r, 32 - hw] = C['CUP_L']

    # Teacup Handle on right (r=36..48, c=48..58)
    draw_ellipse(grid, 42, 52, 6, 5, C['CUP_MINT'])
    draw_ellipse(grid, 42, 52, 3, 2, C['OUT'])

    # Pink Floral Decoration painted on teacup (r=42, c=32)
    draw_ellipse(grid, 42, 32, 3, 3, C['FLOWER_P'])
    grid[42, 32] = C['CALICO_OR']

    # Kitten Head peeking out of teacup (r=12..34, c=20..44)
    draw_ellipse(grid, 22, 32, 10, 11, C['KITTY_W'])
    # Calico patches
    draw_ellipse(grid, 18, 26, 4, 5, C['CALICO_OR'])
    draw_ellipse(grid, 18, 38, 4, 5, C['CALICO_BK'])

    # Pointed Cat Ears (Left r=8..18, c=20..28; Right r=8..18, c=36..44)
    draw_rect(grid, 10, 22, 18, 27, C['CALICO_OR'])
    draw_rect(grid, 10, 37, 18, 42, C['CALICO_BK'])
    # Pink inner ears
    grid[13:17, 24] = C['BLUSH']
    grid[13:17, 40] = C['BLUSH']

    # Sparkling Big Anime Eyes (r=22..26, c=26..38)
    draw_ellipse(grid, 24, 27, 3, 3, C['EYE_BLU'])
    grid[24, 27] = C['EYE_BLK']
    grid[23, 26] = C['KITTY_W'] # star glint
    draw_ellipse(grid, 24, 37, 3, 3, C['EYE_BLU'])
    grid[24, 37] = C['EYE_BLK']
    grid[23, 36] = C['KITTY_W']

    # Tiny pink nose & blush
    grid[26, 32] = C['BLUSH']
    draw_ellipse(grid, 27, 24, 2, 2, C['BLUSH'])
    draw_ellipse(grid, 27, 40, 2, 2, C['BLUSH'])

    # Two little paws resting on teacup rim (r=30..35, c=24..40)
    draw_ellipse(grid, 32, 26, 3, 3, C['KITTY_W'])
    draw_ellipse(grid, 32, 38, 3, 3, C['KITTY_W'])

    apply_outline(grid, C['OUT'])
    return grid

# 8. ASTRONAUT CAT (prod_cute_0008)
def draw_astronaut_cat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'SPACE_D':  hex_to_rgba("#020617"),
        'SPACE_M':  hex_to_rgba("#1E1B4B"),
        'STAR_YEL': hex_to_rgba("#FEF08A"),
        'STAR_W':   hex_to_rgba("#FFFFFF"),
        'SUIT_W':   hex_to_rgba("#F8FAFC"),
        'SUIT_S':   hex_to_rgba("#CBD5E1"),
        'SUIT_CY':  hex_to_rgba("#38BDF8"),
        'GLASS_CY': hex_to_rgba("#E0F2FE"),
        'GLASS_W':  hex_to_rgba("#FFFFFF"),
        'KITTY_W':  hex_to_rgba("#FFFFFF"),
        'PINK_EAR': hex_to_rgba("#F472B6"),
        'BALLOON':  hex_to_rgba("#FACC15"),
        'CORD':     hex_to_rgba("#94A3B8")
    }
    # Deep Cosmos Space background
    for r in range(64):
        grid[r, :] = C['SPACE_D'] if r < 36 else C['SPACE_M']

    # Distant Stars
    for sr, sc in [(6, 12), (18, 8), (10, 52), (54, 10), (58, 56)]:
        grid[sr, sc] = C['STAR_W']

    # Glowing Star Balloon floating on top-left (r=6..20, c=10..24)
    draw_ellipse(grid, 12, 16, 6, 6, C['BALLOON'])
    grid[10:14, 14:18] = C['STAR_YEL']
    # Balloon tether cord running down to cat's paw (r=18..36)
    for r in range(18, 36):
        c_cd = int(16 + (r - 18) * 0.4)
        grid[r, c_cd] = C['CORD']

    # Spacesuit Body (chibi round r=34..52, c=24..46)
    draw_ellipse(grid, 42, 34, 10, 9, C['SUIT_W'])
    grid[42:52, 28:42] = C['SUIT_S']
    # Cyan chest mission patch
    draw_rect(grid, 40, 32, 43, 36, C['SUIT_CY'])

    # Spacesuit Boots & Paws
    draw_ellipse(grid, 51, 28, 4, 3, C['SUIT_CY'])
    draw_ellipse(grid, 51, 40, 4, 3, C['SUIT_CY'])

    # Round Glass Astronaut Helmet (center r=24, c=34, radius 13)
    draw_ellipse(grid, 24, 34, 13, 13, C['GLASS_CY'])

    # Cute White Kitten Face inside helmet
    draw_ellipse(grid, 25, 34, 8, 8, C['KITTY_W'])
    # Cute cat ears inside helmet
    grid[17:21, 28:31] = C['KITTY_W']
    grid[18:21, 29] = C['PINK_EAR']
    grid[17:21, 37:40] = C['KITTY_W']
    grid[18:21, 38] = C['PINK_EAR']

    # Cute face eyes and nose
    grid[25, 31] = C['OUT']
    grid[25, 37] = C['OUT']
    grid[27, 34] = C['PINK_EAR']

    # Helmet Glass Curved Reflection Sheen
    for deg in range(110, 160, 10):
        rad = np.radians(deg)
        hr = int(24 - np.sin(rad) * 11)
        hc = int(34 - np.cos(rad) * 11)
        draw_ellipse(grid, hr, hc, 2, 2, C['GLASS_W'])

    apply_outline(grid, C['OUT'])
    return grid

# 9. PENGUIN WITH EARMUFFS (prod_cute_0009)
def draw_penguin_earmuffs() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'SNOW_W':   hex_to_rgba("#FFFFFF"),
        'SNOW_S':   hex_to_rgba("#BAE6FD"),
        'FUR_D':    hex_to_rgba("#1E293B"),
        'FUR_L':    hex_to_rgba("#475569"),
        'BELLY_W':  hex_to_rgba("#FFFFFF"),
        'BEAK_O':   hex_to_rgba("#F97316"),
        'EAR_RED':  hex_to_rgba("#DC2626"),
        'EAR_FLUFF':hex_to_rgba("#FFFFFF"),
        'SCARF_R':  hex_to_rgba("#DC2626"),
        'SCARF_W':  hex_to_rgba("#F1F5F9"),
        'BLUSH':    hex_to_rgba("#FDA4AF")
    }
    # Snow ground mound at bottom (r=52..64)
    draw_ellipse(grid, 58, 32, 6, 26, C['SNOW_W'])
    grid[56:64, 8:57] = C['SNOW_S']

    # Falling Snowflakes
    for sr, sc in [(8, 12), (14, 52), (24, 8), (42, 56), (10, 32)]:
        grid[sr, sc] = C['SNOW_W']

    # Chibi Round Penguin Body (r=20..54, c=18..46)
    draw_ellipse(grid, 38, 32, 15, 13, C['FUR_D'])
    draw_ellipse(grid, 39, 32, 12, 10, C['BELLY_W'])

    # Round Face & Cheerful Eyes (r=20..36, c=22..42)
    grid[28, 27] = C['OUT']
    grid[28, 37] = C['OUT']
    # Rosy pink cheeks
    draw_ellipse(grid, 30, 25, 2, 2, C['BLUSH'])
    draw_ellipse(grid, 30, 39, 2, 2, C['BLUSH'])

    # Little orange triangle beak
    draw_rect(grid, 29, 31, 31, 33, C['BEAK_O'])

    # Red & White Striped Cozy Winter Scarf wrapped around neck (r=34..44, c=20..44)
    draw_rect(grid, 35, 20, 39, 44, C['SCARF_R'])
    for c in [24, 30, 36, 42]:
        draw_rect(grid, 35, c, 39, c + 2, C['SCARF_W'])
    # Scarf tail dangling down
    draw_rect(grid, 38, 36, 48, 41, C['SCARF_R'])
    draw_rect(grid, 42, 36, 44, 41, C['SCARF_W'])
    # Scarf fringes
    grid[48, 36:42:2] = C['SNOW_W']

    # Big Fluffy Red Earmuffs with white fur trim (r=18..30, Left c=14..22, Right c=42..50)
    draw_ellipse(grid, 26, 18, 6, 5, C['EAR_RED'])
    draw_ellipse(grid, 26, 18, 3, 3, C['EAR_FLUFF'])
    draw_ellipse(grid, 26, 46, 6, 5, C['EAR_RED'])
    draw_ellipse(grid, 26, 46, 3, 3, C['EAR_FLUFF'])

    # Headband connecting earmuffs over head (r=16..20, c=18..46)
    for c in range(18, 47):
        grid[18, c] = C['EAR_RED']

    apply_outline(grid, C['OUT'])
    return grid

# 10. CORGI BUTT (prod_cute_0010)
def draw_corgi_butt() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0D02"),
        'CORGI_OR': hex_to_rgba("#EA580C"),
        'CORGI_L':  hex_to_rgba("#F97316"),
        'CORGI_D':  hex_to_rgba("#9A3412"),
        'FUR_W':    hex_to_rgba("#FFFFFF"),
        'FUR_CRM':  hex_to_rgba("#FEF3C7"),
        'TAIL_NUB': hex_to_rgba("#FFFFFF"),
        'PAD_PK':   hex_to_rgba("#F472B6"),
        'HEART_P':  hex_to_rgba("#FB7185"),
        'HEART_L':  hex_to_rgba("#FDA4AF"),
        'GRASS_L':  hex_to_rgba("#86EFAC"),
        'GRASS_D':  hex_to_rgba("#16A34A")
    }
    # Soft green meadow patch under paws (r=54..60, c=12..52)
    draw_ellipse(grid, 57, 32, 4, 20, C['GRASS_L'])
    for c in range(14, 51, 3):
        grid[54, c] = C['GRASS_D']

    # Heart-shaped Peach Corgi Rear (center r=32, c=32)
    # Left cheek (center r=32, c=24) and Right cheek (center r=32, c=40)
    draw_ellipse(grid, 32, 24, 15, 14, C['CORGI_OR'])
    draw_ellipse(grid, 32, 40, 15, 14, C['CORGI_OR'])
    # Highlights and shades on cheeks
    grid[22:28, 22:26] = C['CORGI_L']
    grid[22:28, 38:42] = C['CORGI_L']
    grid[30:36, 12:15] = C['CORGI_D']
    grid[30:36, 49:52] = C['CORGI_D']

    # White Fluffy "Pants" / Haunches at bottom
    draw_ellipse(grid, 36, 25, 10, 11, C['FUR_W'])
    draw_ellipse(grid, 36, 39, 10, 11, C['FUR_W'])
    grid[40:48, 20:44] = C['FUR_CRM']

    # Fluffy Nub Tail at top center (r=16..24, c=28..36)
    draw_ellipse(grid, 20, 32, 5, 5, C['TAIL_NUB'])
    grid[22, 30:35] = C['FUR_CRM']

    # Two Cute Back Paws sticking out at bottom (Left r=48..56, c=16..24; Right r=48..56, c=40..48)
    draw_ellipse(grid, 51, 20, 4, 5, C['FUR_W'])
    draw_ellipse(grid, 51, 44, 4, 5, C['FUR_W'])
    # Pink Paw Beans / Toe Pads
    draw_ellipse(grid, 51, 20, 2, 3, C['PAD_PK'])
    draw_ellipse(grid, 51, 44, 2, 3, C['PAD_PK'])
    # Little toe beans
    grid[48, 18] = C['PAD_PK']
    grid[48, 22] = C['PAD_PK']
    grid[48, 42] = C['PAD_PK']
    grid[48, 46] = C['PAD_PK']

    # Floating Pink Love Hearts in air
    for hr, hc in [(12, 16), (10, 48), (24, 54)]:
        draw_ellipse(grid, hr, hc, 3, 3, C['HEART_P'])
        grid[hr - 1, hc] = C['HEART_L']

    apply_outline(grid, C['OUT'])
    return grid

CUTE_ARTWORKS = [
    ("prod_cute_0001", "Boba Milk Tea",         "cute", draw_boba_tea),
    ("prod_cute_0002", "Happy Avocado",         "cute", draw_happy_avocado),
    ("prod_cute_0003", "Baby Chick",            "cute", draw_baby_chick),
    ("prod_cute_0004", "Strawberry Milk",       "cute", draw_strawberry_milk),
    ("prod_cute_0005", "Sleeping Fox",          "cute", draw_sleeping_fox),
    ("prod_cute_0006", "Sleepy Sloth",          "cute", draw_sleepy_sloth),
    ("prod_cute_0007", "Kitty in Teacup",       "cute", draw_kitty_in_teacup),
    ("prod_cute_0008", "Astronaut Cat",         "cute", draw_astronaut_cat),
    ("prod_cute_0009", "Penguin with Earmuffs", "cute", draw_penguin_earmuffs),
    ("prod_cute_0010", "Corgi Butt",            "cute", draw_corgi_butt),
]
