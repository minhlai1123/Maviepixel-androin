"""
Production Pixel Artworks Generator - Batch 2: Cute
Contains 40 production artworks for 'cute' category (prod_cute_0011 -> 0050).
Palette sweet spot: 10-16 distinct colors.
Resolution: 64x64 RGBA.
Crisp silhouettes, distinct pixel-art shapes with apply_outline.
"""

import numpy as np
from .common import (
    hex_to_rgba, draw_rect, draw_circle, draw_ellipse,
    draw_line, draw_triangle, draw_ring, apply_outline
)

# 11. CHIBI PANDA WITH BAMBOO (prod_cute_0011)
def draw_chibi_panda_bamboo() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'PASTEL_GRN':hex_to_rgba("#DCFCE7"),
        'FUR_WHT':   hex_to_rgba("#FFFFFF"),
        'FUR_SHD':   hex_to_rgba("#E2E8F0"),
        'FUR_BLK':   hex_to_rgba("#27272A"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'BAMBOO_DK': hex_to_rgba("#15803D"),
        'BAMBOO_L':  hex_to_rgba("#4ADE80"),
        'EYE_SHINE': hex_to_rgba("#FFFFFF"),
        'PUPIL_BLK': hex_to_rgba("#09090B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['PASTEL_GRN'])
    # Round panda ears
    draw_circle(grid, 18, 18, 6, C['FUR_BLK'])
    draw_circle(grid, 18, 46, 6, C['FUR_BLK'])
    # Chubby white head
    draw_circle(grid, 28, 32, 16, C['FUR_WHT'])
    grid[38:44, 22:42] = C['FUR_SHD']
    # Black eye patches tilted cute
    draw_ellipse(grid, 27, 24, 5, 4, C['FUR_BLK'])
    draw_ellipse(grid, 27, 40, 5, 4, C['FUR_BLK'])
    grid[26, 23] = C['EYE_SHINE']
    grid[26, 39] = C['EYE_SHINE']
    # Tiny snout & blushing cheeks
    draw_circle(grid, 32, 32, 2, C['FUR_BLK'])
    draw_ellipse(grid, 33, 19, 2, 4, C['CHEEK_PNK'])
    draw_ellipse(grid, 33, 45, 2, 4, C['CHEEK_PNK'])
    # Chubby seated body & black paws holding bamboo
    draw_ellipse(grid, 48, 32, 12, 14, C['FUR_WHT'])
    draw_circle(grid, 46, 20, 6, C['FUR_BLK'])
    draw_circle(grid, 46, 44, 6, C['FUR_BLK'])
    # Fresh green bamboo stalk
    draw_line(grid, 20, 32, 58, 32, C['BAMBOO_DK'], 4)
    grid[24:54, 31:33] = C['BAMBOO_L']
    grid[22, 28:36] = C['BAMBOO_DK']
    grid[38, 28:36] = C['BAMBOO_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 12. CHIBI KITTEN WITH YARN (prod_cute_0012)
def draw_chibi_kitten_yarn() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'RUG_PALE':  hex_to_rgba("#FEF3C7"),
        'FUR_ORNG':  hex_to_rgba("#FB923C"),
        'FUR_CREAM': hex_to_rgba("#FED7AA"),
        'EAR_PINK':  hex_to_rgba("#F472B6"),
        'CHEEK_PNK': hex_to_rgba("#FBCFE8"),
        'EYE_BLUE':  hex_to_rgba("#38BDF8"),
        'EYE_PUPIL': hex_to_rgba("#0F172A"),
        'EYE_SPEC':  hex_to_rgba("#FFFFFF"),
        'YARN_DK':   hex_to_rgba("#DC2626"),
        'YARN_RED':  hex_to_rgba("#EF4444"),
        'YARN_HI':   hex_to_rgba("#FCA5A5"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['RUG_PALE'])
    # Pointed kitty ears
    draw_triangle(grid, (14, 16), (24, 12), (22, 22), C['FUR_ORNG'])
    draw_triangle(grid, (14, 48), (24, 42), (22, 52), C['FUR_ORNG'])
    grid[18:22, 16:20] = C['EAR_PINK']
    grid[18:22, 44:48] = C['EAR_PINK']
    # Round kitten face
    draw_circle(grid, 28, 32, 15, C['FUR_ORNG'])
    grid[30:40, 24:40] = C['FUR_CREAM']
    # Big sparkling blue anime eyes
    draw_circle(grid, 26, 24, 4, C['EYE_BLUE'])
    draw_circle(grid, 26, 40, 4, C['EYE_BLUE'])
    grid[26, 24] = C['EYE_PUPIL']
    grid[26, 40] = C['EYE_PUPIL']
    grid[25, 23] = C['EYE_SPEC']
    grid[25, 39] = C['EYE_SPEC']
    # Blush cheeks & nose
    draw_circle(grid, 32, 18, 3, C['CHEEK_PNK'])
    draw_circle(grid, 32, 46, 3, C['CHEEK_PNK'])
    grid[30, 32] = C['EAR_PINK']
    # Tiny body cuddling ball of red yarn
    draw_ellipse(grid, 46, 26, 8, 10, C['FUR_ORNG'])
    # Spherical yarn ball
    draw_circle(grid, 46, 44, 11, C['YARN_RED'])
    grid[42:50, 40:48] = C['YARN_DK']
    grid[38:42, 42:46] = C['YARN_HI']
    # Loose yarn thread looping
    draw_line(grid, 48, 34, 54, 28, C['YARN_RED'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 13. CHIBI SHIBA INU HAT (prod_cute_0013)
def draw_chibi_shiba_hat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_TEAL':   hex_to_rgba("#CCFBF1"),
        'FUR_GOLD':  hex_to_rgba("#F59E0B"),
        'FUR_DK':    hex_to_rgba("#D97706"),
        'FUR_WHT':   hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'NOSE_BLK':  hex_to_rgba("#09090B"),
        'HAT_GRN':   hex_to_rgba("#15803D"),
        'HAT_BRIM':  hex_to_rgba("#22C55E"),
        'EYE_BLK':   hex_to_rgba("#18181B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_TEAL'])
    # Shiba head
    draw_circle(grid, 32, 32, 16, C['FUR_GOLD'])
    # White muzzle and eyebrows
    draw_ellipse(grid, 36, 32, 7, 10, C['FUR_WHT'])
    grid[22, 24:27] = C['FUR_WHT']
    grid[22, 37:40] = C['FUR_WHT']
    # Triangular perked ears
    draw_triangle(grid, (18, 16), (26, 14), (24, 24), C['FUR_GOLD'])
    draw_triangle(grid, (18, 48), (26, 40), (24, 50), C['FUR_GOLD'])
    # Little green bucket hat on head
    draw_rect(grid, 12, 22, 20, 42, C['HAT_GRN'])
    draw_ellipse(grid, 20, 32, 3, 14, C['HAT_BRIM'])
    # Cheerful black dot eyes & nose
    draw_circle(grid, 30, 24, 2, C['EYE_BLK'])
    draw_circle(grid, 30, 40, 2, C['EYE_BLK'])
    grid[29, 23] = C['EYE_HI']
    grid[29, 39] = C['EYE_HI']
    draw_circle(grid, 33, 32, 2, C['NOSE_BLK'])
    # Pink round blushing cheeks
    draw_circle(grid, 36, 20, 3, C['CHEEK_PNK'])
    draw_circle(grid, 36, 44, 3, C['CHEEK_PNK'])
    # Paws resting on bottom
    draw_ellipse(grid, 52, 24, 4, 6, C['FUR_WHT'])
    draw_ellipse(grid, 52, 40, 4, 6, C['FUR_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 14. CHIBI BUNNY IN TEACUP (prod_cute_0014)
def draw_chibi_bunny_teacup() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'WALL_PINK': hex_to_rgba("#FCE7F3"),
        'CUP_BLU':   hex_to_rgba("#60A5FA"),
        'CUP_DK':    hex_to_rgba("#2563EB"),
        'CUP_HI':    hex_to_rgba("#BFDBFE"),
        'TEA_AMBER': hex_to_rgba("#D97706"),
        'BUNNY_WHT': hex_to_rgba("#FFFFFF"),
        'BUNNY_SHD': hex_to_rgba("#E2E8F0"),
        'EAR_PINK':  hex_to_rgba("#F472B6"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['WALL_PINK'])
    # Tall upright bunny ears
    draw_ellipse(grid, 14, 26, 12, 4, C['BUNNY_WHT'])
    draw_ellipse(grid, 14, 38, 12, 4, C['BUNNY_WHT'])
    grid[8:18, 25:27] = C['EAR_PINK']
    grid[8:18, 37:39] = C['EAR_PINK']
    # Fluffy bunny head peeking out
    draw_circle(grid, 28, 32, 12, C['BUNNY_WHT'])
    grid[32:38, 26:38] = C['BUNNY_SHD']
    # Big sparkling black eyes
    draw_circle(grid, 28, 27, 2, C['EYE_BLK'])
    draw_circle(grid, 28, 37, 2, C['EYE_BLK'])
    grid[27, 26] = C['EYE_HI']
    grid[27, 36] = C['EYE_HI']
    grid[31, 32] = C['EAR_PINK']
    # Pastel ceramic teacup
    draw_ellipse(grid, 38, 32, 4, 18, C['TEA_AMBER'])
    draw_rect(grid, 38, 16, 56, 48, C['CUP_BLU'])
    draw_ellipse(grid, 56, 32, 4, 16, C['CUP_DK'])
    grid[40:54, 18:24] = C['CUP_HI']
    # Cup handle
    draw_ring(grid, 46, 51, 6, 2, C['CUP_BLU'])
    # Two paws clinging to rim
    draw_circle(grid, 38, 24, 3, C['BUNNY_WHT'])
    draw_circle(grid, 38, 40, 3, C['BUNNY_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 15. CHIBI HAMSTER STRAWBERRY (prod_cute_0015)
def draw_chibi_hamster_strawberry() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_YEL':    hex_to_rgba("#FEF9C3"),
        'FUR_GOLD':  hex_to_rgba("#FBBF24"),
        'FUR_CREAM': hex_to_rgba("#FFFBEB"),
        'EAR_PINK':  hex_to_rgba("#F472B6"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'STRAW_RED': hex_to_rgba("#EF4444"),
        'STRAW_DK':  hex_to_rgba("#B91C1C"),
        'LEAF_GRN':  hex_to_rgba("#22C55E"),
        'SEED_YEL':  hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_YEL'])
    # Round round ears
    draw_circle(grid, 18, 18, 5, C['FUR_GOLD'])
    draw_circle(grid, 18, 46, 5, C['FUR_GOLD'])
    grid[18, 18] = C['EAR_PINK']
    grid[18, 46] = C['EAR_PINK']
    # Enormous plump hamster cheeks body
    draw_ellipse(grid, 34, 32, 16, 18, C['FUR_GOLD'])
    draw_ellipse(grid, 36, 32, 12, 12, C['FUR_CREAM'])
    # Shiny black eyes
    draw_circle(grid, 28, 22, 3, C['EYE_BLK'])
    draw_circle(grid, 28, 42, 3, C['EYE_BLK'])
    grid[27, 21] = C['EYE_HI']
    grid[27, 41] = C['EYE_HI']
    # Giant ripe red strawberry hugged by paws
    draw_triangle(grid, (34, 24), (34, 40), (52, 32), C['STRAW_RED'])
    grid[42:50, 28:36] = C['STRAW_DK']
    # Green calyx leaves
    draw_triangle(grid, (30, 32), (35, 26), (35, 38), C['LEAF_GRN'])
    # Tiny yellow strawberry seeds
    grid[38, 28] = C['SEED_YEL']
    grid[38, 36] = C['SEED_YEL']
    grid[44, 32] = C['SEED_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 16. CHIBI BABY OTTER CLAM (prod_cute_0016)
def draw_chibi_baby_otter_clam() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A30"),
        'WATER_BLU': hex_to_rgba("#7DD3FC"),
        'WATER_DK':  hex_to_rgba("#0284C7"),
        'FUR_BRN':   hex_to_rgba("#78350F"),
        'FUR_TAN':   hex_to_rgba("#D97706"),
        'FUR_CREAM': hex_to_rgba("#FEF3C7"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'NOSE_BLK':  hex_to_rgba("#18181B"),
        'CLAM_PURP': hex_to_rgba("#A855F7"),
        'PEARL_WHT': hex_to_rgba("#FFFFFF"),
    }
    # Floating on back in water ripples
    draw_rect(grid, 0, 0, 63, 63, C['WATER_BLU'])
    draw_ellipse(grid, 34, 32, 22, 28, C['WATER_DK'])
    # Otter body floating supine
    draw_ellipse(grid, 36, 32, 18, 14, C['FUR_BRN'])
    draw_ellipse(grid, 38, 32, 14, 8, C['FUR_CREAM'])
    # Round head floating at top
    draw_circle(grid, 20, 32, 10, C['FUR_TAN'])
    draw_ellipse(grid, 22, 32, 6, 8, C['FUR_CREAM'])
    # Cute closed happy curved eyes
    grid[19, 28] = C['NOSE_BLK']
    grid[19, 36] = C['NOSE_BLK']
    grid[22, 32] = C['NOSE_BLK']
    draw_circle(grid, 22, 24, 2, C['CHEEK_PNK'])
    draw_circle(grid, 22, 40, 2, C['CHEEK_PNK'])
    # Clam shell held on tummy
    draw_ellipse(grid, 42, 32, 6, 8, C['CLAM_PURP'])
    grid[42, 32] = C['PEARL_WHT']
    # Tiny paws clutching shell
    draw_circle(grid, 42, 24, 3, C['FUR_BRN'])
    draw_circle(grid, 42, 40, 3, C['FUR_BRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 17. CHIBI PENGUIN ICECREAM (prod_cute_0017)
def draw_chibi_penguin_icecream() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'ICE_BG':    hex_to_rgba("#E0F2FE"),
        'BODY_BLK':  hex_to_rgba("#18181B"),
        'BELLY_WHT': hex_to_rgba("#FFFFFF"),
        'BEAK_ORNG': hex_to_rgba("#F97316"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'CONE_BRN':  hex_to_rgba("#B45309"),
        'CONE_LGT':  hex_to_rgba("#FDE68A"),
        'SCOOP_PNK': hex_to_rgba("#EC4899"),
        'CHERRY_RED':hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ICE_BG'])
    # Round tear-shaped penguin body
    draw_ellipse(grid, 34, 28, 18, 14, C['BODY_BLK'])
    draw_ellipse(grid, 36, 28, 14, 10, C['BELLY_WHT'])
    # Orange beak & blush
    draw_triangle(grid, (26, 28), (30, 25), (30, 31), C['BEAK_ORNG'])
    grid[24, 22] = C['BODY_BLK']
    grid[24, 34] = C['BODY_BLK']
    draw_circle(grid, 28, 20, 2, C['CHEEK_PNK'])
    draw_circle(grid, 28, 36, 2, C['CHEEK_PNK'])
    # Little flipper holding giant ice cream cone
    draw_triangle(grid, (42, 48), (42, 56), (58, 52), C['CONE_BRN'])
    grid[44:54, 50:54] = C['CONE_LGT']
    # Pink strawberry ice cream scoop
    draw_circle(grid, 36, 52, 7, C['SCOOP_PNK'])
    grid[28:31, 51:53] = C['CHERRY_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 18. CHIBI FOX CUB LEAVES (prod_cute_0018)
def draw_chibi_fox_cub_leaves() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'FOREST_BG': hex_to_rgba("#FEF3C7"),
        'FOX_ORNG':  hex_to_rgba("#EA580C"),
        'FOX_DK':    hex_to_rgba("#C2410C"),
        'FOX_WHT':   hex_to_rgba("#FFFFFF"),
        'EAR_DK':    hex_to_rgba("#27272A"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'LEAF_GOLD': hex_to_rgba("#F59E0B"),
        'LEAF_RED':  hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['FOREST_BG'])
    # Huge oversized fox ears
    draw_triangle(grid, (12, 14), (26, 10), (22, 24), C['FOX_ORNG'])
    draw_triangle(grid, (12, 50), (26, 40), (22, 54), C['FOX_ORNG'])
    grid[12:16, 13:17] = C['EAR_DK']
    grid[12:16, 47:51] = C['EAR_DK']
    # Large triangular fox cub face
    draw_circle(grid, 30, 32, 15, C['FOX_ORNG'])
    draw_triangle(grid, (28, 20), (28, 44), (40, 32), C['FOX_WHT'])
    # Big sparkling black eyes
    draw_circle(grid, 27, 24, 3, C['EYE_BLK'])
    draw_circle(grid, 27, 40, 3, C['EYE_BLK'])
    grid[26, 23] = C['EYE_HI']
    grid[26, 39] = C['EYE_HI']
    grid[34, 32] = C['EYE_BLK']
    # Autumn maple leaves around head
    draw_circle(grid, 18, 32, 4, C['LEAF_RED'])
    draw_circle(grid, 46, 18, 4, C['LEAF_GOLD'])
    draw_circle(grid, 48, 46, 4, C['LEAF_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 19. CHIBI KOALA EUCALYPTUS (prod_cute_0019)
def draw_chibi_koala_eucalyptus() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_PALE':  hex_to_rgba("#E0F2FE"),
        'BRANCH_BRN':hex_to_rgba("#78350F"),
        'FUR_GRY':   hex_to_rgba("#94A3B8"),
        'FUR_DK':    hex_to_rgba("#64748B"),
        'FUR_WHT':   hex_to_rgba("#F1F5F9"),
        'NOSE_BLK':  hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'LEAF_GRN':  hex_to_rgba("#16A34A"),
        'LEAF_HI':   hex_to_rgba("#4ADE80"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_PALE'])
    # Eucalyptus tree branch upright on right
    draw_rect(grid, 0, 48, 63, 56, C['BRANCH_BRN'])
    # Giant fluffy round ears with white fringe
    draw_circle(grid, 20, 16, 8, C['FUR_GRY'])
    draw_circle(grid, 20, 40, 8, C['FUR_GRY'])
    draw_circle(grid, 20, 16, 5, C['FUR_WHT'])
    draw_circle(grid, 20, 40, 5, C['FUR_WHT'])
    # Round gray koala head
    draw_circle(grid, 28, 28, 14, C['FUR_GRY'])
    # Large black oval leather nose
    draw_ellipse(grid, 28, 28, 6, 4, C['NOSE_BLK'])
    # Cute little eyes and blush
    grid[24, 20] = C['NOSE_BLK']
    grid[24, 36] = C['NOSE_BLK']
    draw_circle(grid, 30, 18, 2, C['CHEEK_PNK'])
    draw_circle(grid, 30, 38, 2, C['CHEEK_PNK'])
    # Eucalyptus sprig in mouth
    draw_ellipse(grid, 34, 18, 4, 6, C['LEAF_GRN'])
    grid[34, 18] = C['LEAF_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 20. CHIBI SLOTH ON BRANCH (prod_cute_0020)
def draw_chibi_sloth_branch() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'JUNGLE_BG': hex_to_rgba("#DCFCE7"),
        'BRANCH_BRN':hex_to_rgba("#78350F"),
        'FUR_DK':    hex_to_rgba("#9A3412"),
        'FUR_M':     hex_to_rgba("#D97706"),
        'FACE_CREAM':hex_to_rgba("#FEF3C7"),
        'EYE_PATCH': hex_to_rgba("#78350F"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'LEAF_EMER': hex_to_rgba("#16A34A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['JUNGLE_BG'])
    # Diagonal branch hanging from
    draw_line(grid, 16, 0, 16, 63, C['BRANCH_BRN'], 6)
    grid[10:14, 12:18] = C['LEAF_EMER']
    # Sloth hanging upside down from branch
    draw_ellipse(grid, 34, 32, 14, 16, C['FUR_M'])
    grid[38:46, 24:40] = C['FUR_DK']
    # Round head facing forward smiling peacefully
    draw_circle(grid, 32, 32, 11, C['FACE_CREAM'])
    # Brown eye mask stripes
    draw_line(grid, 30, 22, 30, 28, C['EYE_PATCH'], 3)
    draw_line(grid, 30, 36, 30, 42, C['EYE_PATCH'], 3)
    grid[30, 25] = C['EYE_BLK']
    grid[30, 39] = C['EYE_BLK']
    # Happy sleepy smile & pink blush
    draw_circle(grid, 34, 24, 2, C['CHEEK_PNK'])
    draw_circle(grid, 34, 40, 2, C['CHEEK_PNK'])
    grid[36, 32] = C['EYE_BLK']
    # Curved claws hooked over branch
    draw_line(grid, 22, 22, 16, 22, C['FACE_CREAM'], 2)
    draw_line(grid, 22, 42, 16, 42, C['FACE_CREAM'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 21. CHIBI CORGI LOAF (prod_cute_0021)
def draw_chibi_corgi_loaf() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'FLOOR_PALE':hex_to_rgba("#FEF3C7"),
        'CORGI_GOLD':hex_to_rgba("#F59E0B"),
        'CORGI_DK':  hex_to_rgba("#D97706"),
        'CORGI_WHT': hex_to_rgba("#FFFFFF"),
        'NOSE_BLK':  hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'EAR_PINK':  hex_to_rgba("#FBCFE8"),
        'HEART_RED': hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['FLOOR_PALE'])
    # Big tall triangular fox ears
    draw_triangle(grid, (14, 18), (24, 14), (22, 26), C['CORGI_GOLD'])
    draw_triangle(grid, (14, 46), (24, 38), (22, 50), C['CORGI_GOLD'])
    grid[18:22, 18:22] = C['EAR_PINK']
    grid[18:22, 42:46] = C['EAR_PINK']
    # Corgi loaf loafing body
    draw_ellipse(grid, 42, 32, 14, 20, C['CORGI_GOLD'])
    # White chest blaze and muzzle
    draw_circle(grid, 30, 32, 14, C['CORGI_GOLD'])
    draw_triangle(grid, (22, 32), (36, 24), (36, 40), C['CORGI_WHT'])
    # Happy closed curved eyes & black nose
    grid[28, 24] = C['NOSE_BLK']
    grid[28, 40] = C['NOSE_BLK']
    grid[34, 32] = C['NOSE_BLK']
    draw_circle(grid, 34, 20, 2, C['CHEEK_PNK'])
    draw_circle(grid, 34, 44, 2, C['CHEEK_PNK'])
    # Cute little heart icon above corgi
    grid[10, 32] = C['HEART_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 22. CHIBI AXOLOTL BUBBLE (prod_cute_0022)
def draw_chibi_axolotl_bubble() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'AQUA_PALE': hex_to_rgba("#CCFBF1"),
        'BODY_PINK': hex_to_rgba("#FBCFE8"),
        'BODY_DK':   hex_to_rgba("#F472B6"),
        'GILL_RED':  hex_to_rgba("#FB7185"),
        'GILL_DK':   hex_to_rgba("#E11D48"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'BUBBLE_CYN':hex_to_rgba("#67E8F9"),
        'BUBBLE_HI': hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['AQUA_PALE'])
    # Feathery external gill frills on sides
    for r in [22, 28, 34]:
        draw_line(grid, r, 12, r, 22, C['GILL_RED'], 2)
        draw_line(grid, r, 42, r, 52, C['GILL_RED'], 2)
    # Wide round pale pink axolotl head
    draw_ellipse(grid, 30, 32, 14, 16, C['BODY_PINK'])
    # Black button eyes spaced far apart
    draw_circle(grid, 28, 22, 3, C['EYE_BLK'])
    draw_circle(grid, 28, 42, 3, C['EYE_BLK'])
    grid[27, 21] = C['EYE_HI']
    grid[27, 41] = C['EYE_HI']
    # Sweet wide simple mouth smile
    grid[35, 30:35] = C['BODY_DK']
    # Little floating water bubbles
    draw_circle(grid, 12, 24, 4, C['BUBBLE_CYN'])
    grid[11, 23] = C['BUBBLE_HI']
    draw_circle(grid, 48, 46, 3, C['BUBBLE_CYN'])
    apply_outline(grid, C['OUT'])
    return grid

# 23. CHIBI SEAL PUP SNOW (prod_cute_0023)
def draw_chibi_seal_pup_snow() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A30"),
        'ICE_BLU':   hex_to_rgba("#BAE6FD"),
        'SNOW_WHT':  hex_to_rgba("#FFFFFF"),
        'PUP_WHT':   hex_to_rgba("#F8FAFC"),
        'PUP_SHD':   hex_to_rgba("#E2E8F0"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'NOSE_BLK':  hex_to_rgba("#18181B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ICE_BLU'])
    draw_rect(grid, 48, 0, 63, 63, C['SNOW_WHT'])
    # Round chubby harp seal pup blob body
    draw_ellipse(grid, 36, 32, 16, 22, C['PUP_WHT'])
    grid[42:50, 18:46] = C['PUP_SHD']
    # Huge glossy dark black eyes
    draw_circle(grid, 32, 22, 5, C['EYE_BLK'])
    draw_circle(grid, 32, 42, 5, C['EYE_BLK'])
    grid[30:32, 21:23] = C['EYE_HI']
    grid[30:32, 41:43] = C['EYE_HI']
    # Nose & whiskers
    draw_circle(grid, 38, 32, 3, C['NOSE_BLK'])
    draw_circle(grid, 38, 16, 2, C['CHEEK_PNK'])
    draw_circle(grid, 38, 48, 2, C['CHEEK_PNK'])
    # Little side flippers
    draw_ellipse(grid, 44, 14, 4, 6, C['PUP_WHT'])
    draw_ellipse(grid, 44, 50, 4, 6, C['PUP_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 24. CHIBI HEDGEHOG APPLE (prod_cute_0024)
def draw_chibi_hedgehog_apple() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'MEADOW_BG': hex_to_rgba("#FEF9C3"),
        'SPINE_DK':  hex_to_rgba("#451A03"),
        'SPINE_M':   hex_to_rgba("#78350F"),
        'BELLY_CREAM':hex_to_rgba("#FED7AA"),
        'NOSE_BLK':  hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'APPLE_RED': hex_to_rgba("#DC2626"),
        'APPLE_HI':  hex_to_rgba("#F87171"),
        'LEAF_GRN':  hex_to_rgba("#16A34A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['MEADOW_BG'])
    # Spiky quill coat
    draw_circle(grid, 34, 30, 18, C['SPINE_M'])
    grid[18:48, 14:32] = C['SPINE_DK']
    # Soft cream face pointed right
    draw_ellipse(grid, 38, 38, 10, 12, C['BELLY_CREAM'])
    grid[36, 42] = C['NOSE_BLK']
    grid[38, 48] = C['NOSE_BLK'] # Snout tip
    draw_circle(grid, 40, 38, 2, C['CHEEK_PNK'])
    # Bright red apple carried on back spines
    draw_circle(grid, 22, 24, 8, C['APPLE_RED'])
    grid[18:22, 22:26] = C['APPLE_HI']
    draw_triangle(grid, (12, 26), (16, 28), (16, 24), C['LEAF_GRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 25. CHIBI RED PANDA APPLE (prod_cute_0025)
def draw_chibi_red_panda_apple() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_MINT':   hex_to_rgba("#D1FAE5"),
        'FUR_RED':   hex_to_rgba("#C2410C"),
        'FUR_DK':    hex_to_rgba("#7C2D12"),
        'FUR_WHT':   hex_to_rgba("#FFFFFF"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'TAIL_STRIPE':hex_to_rgba("#EA580C"),
        'APPLE_RED': hex_to_rgba("#EF4444"),
        'APPLE_DK':  hex_to_rgba("#DC2626"),
        'LEAF_GRN':  hex_to_rgba("#16A34A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_MINT'])
    # Fluffy ears with white interior
    draw_triangle(grid, (14, 16), (24, 12), (22, 24), C['FUR_RED'])
    draw_triangle(grid, (14, 48), (24, 40), (22, 52), C['FUR_RED'])
    grid[18:22, 16:20] = C['FUR_WHT']
    grid[18:22, 44:48] = C['FUR_WHT']
    # Striped ringed bushy tail curling behind
    draw_ellipse(grid, 46, 46, 10, 14, C['FUR_RED'])
    grid[40:48, 42:50] = C['TAIL_STRIPE']
    # Red panda face with white tear marks
    draw_circle(grid, 28, 32, 15, C['FUR_RED'])
    grid[30:38, 22:26] = C['FUR_WHT']
    grid[30:38, 38:42] = C['FUR_WHT']
    draw_circle(grid, 34, 32, 3, C['FUR_WHT'])
    grid[33, 32] = C['EYE_BLK']
    # Big sparkling black eyes
    draw_circle(grid, 26, 24, 3, C['EYE_BLK'])
    draw_circle(grid, 26, 40, 3, C['EYE_BLK'])
    grid[25, 23] = C['EYE_HI']
    grid[25, 39] = C['EYE_HI']
    draw_circle(grid, 32, 18, 2, C['CHEEK_PNK'])
    draw_circle(grid, 32, 46, 2, C['CHEEK_PNK'])
    # Red apple held in front paws
    draw_circle(grid, 46, 28, 8, C['APPLE_RED'])
    grid[48:52, 26:32] = C['APPLE_DK']
    draw_triangle(grid, (38, 28), (41, 26), (41, 30), C['LEAF_GRN'])
    # Dark paws hugging apple
    draw_circle(grid, 44, 20, 3, C['FUR_DK'])
    draw_circle(grid, 46, 36, 3, C['FUR_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 26. CHIBI DUCKLING RAINCOAT (prod_cute_0026)
def draw_chibi_duckling_raincoat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'RAIN_BG':   hex_to_rgba("#BAE6FD"),
        'DUCK_YEL':  hex_to_rgba("#FDE047"),
        'BEAK_ORNG': hex_to_rgba("#F97316"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'COAT_BLU':  hex_to_rgba("#3B82F6"),
        'COAT_DK':   hex_to_rgba("#1D4ED8"),
        'BOOTS_RED': hex_to_rgba("#EF4444"),
        'PUDDLE_CYN':hex_to_rgba("#38BDF8"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['RAIN_BG'])
    # Water puddle at bottom
    draw_ellipse(grid, 56, 32, 6, 24, C['PUDDLE_CYN'])
    # Blue raincoat hood & coat
    draw_circle(grid, 26, 32, 15, C['COAT_BLU'])
    draw_rect(grid, 36, 22, 50, 42, C['COAT_BLU'])
    grid[38:50, 36:42] = C['COAT_DK']
    # Yellow fuzzy duck face inside hood
    draw_circle(grid, 28, 32, 10, C['DUCK_YEL'])
    # Flat duck bill beak
    draw_ellipse(grid, 32, 32, 3, 6, C['BEAK_ORNG'])
    # Black eyes
    draw_circle(grid, 26, 26, 2, C['EYE_BLK'])
    draw_circle(grid, 26, 38, 2, C['EYE_BLK'])
    grid[25, 25] = C['EYE_HI']
    grid[25, 37] = C['EYE_HI']
    # Red rain boots splashing
    draw_rect(grid, 50, 24, 56, 30, C['BOOTS_RED'])
    draw_rect(grid, 50, 34, 56, 40, C['BOOTS_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 27. CHIBI FROG RAINDROP LEAF (prod_cute_0027)
def draw_chibi_frog_raindrop_leaf() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#064E3B"),
        'POND_BG':   hex_to_rgba("#CFFAFE"),
        'FROG_GRN':  hex_to_rgba("#22C55E"),
        'FROG_DK':   hex_to_rgba("#15803D"),
        'FROG_LGT':  hex_to_rgba("#86EFAC"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'LEAF_EMER': hex_to_rgba("#10B981"),
        'DROP_CYAN': hex_to_rgba("#38BDF8"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['POND_BG'])
    # Giant lotus leaf held as umbrella overhead
    draw_ellipse(grid, 14, 32, 6, 26, C['LEAF_EMER'])
    grid[12, 32] = C['DROP_CYAN']
    draw_line(grid, 18, 32, 38, 32, C['FROG_DK'], 2)
    # Huge frog bulging eyes
    draw_circle(grid, 26, 22, 6, C['FROG_GRN'])
    draw_circle(grid, 26, 42, 6, C['FROG_GRN'])
    draw_circle(grid, 26, 22, 3, C['EYE_BLK'])
    draw_circle(grid, 26, 42, 3, C['EYE_BLK'])
    grid[25, 21] = C['EYE_HI']
    grid[25, 41] = C['EYE_HI']
    # Round squat frog body
    draw_ellipse(grid, 38, 32, 12, 16, C['FROG_GRN'])
    draw_ellipse(grid, 40, 32, 8, 10, C['FROG_LGT'])
    # Blushing pink cheeks
    draw_circle(grid, 34, 18, 2, C['CHEEK_PNK'])
    draw_circle(grid, 34, 46, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 28. CHIBI OWL NIGHTCAP (prod_cute_0028)
def draw_chibi_owl_nightcap() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E1B4B"),
        'NIGHT_BG':  hex_to_rgba("#312E81"),
        'OWL_BRN':   hex_to_rgba("#78350F"),
        'OWL_CREAM': hex_to_rgba("#FEF3C7"),
        'EYE_GOLD':  hex_to_rgba("#FACC15"),
        'PUPIL_BLK': hex_to_rgba("#09090B"),
        'BEAK_ORNG': hex_to_rgba("#F97316"),
        'CAP_BLU':   hex_to_rgba("#60A5FA"),
        'POMPOM_WHT':hex_to_rgba("#FFFFFF"),
        'MOON_STAR': hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['NIGHT_BG'])
    grid[8, 12] = C['MOON_STAR']
    # Striped sleeping nightcap drooping
    draw_triangle(grid, (10, 20), (22, 18), (22, 44), C['CAP_BLU'])
    draw_circle(grid, 8, 18, 4, C['POMPOM_WHT'])
    # Round rotund owl body & face
    draw_circle(grid, 34, 32, 16, C['OWL_BRN'])
    draw_circle(grid, 32, 24, 7, C['OWL_CREAM'])
    draw_circle(grid, 32, 40, 7, C['OWL_CREAM'])
    # Enormous golden owl eyes
    draw_circle(grid, 32, 24, 4, C['EYE_GOLD'])
    draw_circle(grid, 32, 40, 4, C['EYE_GOLD'])
    draw_circle(grid, 32, 24, 2, C['PUPIL_BLK'])
    draw_circle(grid, 32, 40, 2, C['PUPIL_BLK'])
    # Little beak
    draw_triangle(grid, (34, 32), (38, 30), (38, 34), C['BEAK_ORNG'])
    apply_outline(grid, C['OUT'])
    return grid

# 29. CHIBI BEAR HONEY POT (prod_cute_0029)
def draw_chibi_bear_honey_pot() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_HONEY':  hex_to_rgba("#FEF9C3"),
        'BEAR_BRN':  hex_to_rgba("#92400E"),
        'BEAR_LGT':  hex_to_rgba("#B45309"),
        'SNOUT_CREAM':hex_to_rgba("#FED7AA"),
        'NOSE_BLK':  hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'POT_CLAY':  hex_to_rgba("#EA580C"),
        'HONEY_GLD': hex_to_rgba("#FACC15"),
        'HONEY_LGT': hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_HONEY'])
    # Round teddy bear ears
    draw_circle(grid, 18, 18, 5, C['BEAR_BRN'])
    draw_circle(grid, 18, 46, 5, C['BEAR_BRN'])
    # Chubby bear head
    draw_circle(grid, 28, 32, 14, C['BEAR_BRN'])
    draw_ellipse(grid, 32, 32, 6, 8, C['SNOUT_CREAM'])
    grid[30, 32] = C['NOSE_BLK']
    grid[26, 24] = C['NOSE_BLK']
    grid[26, 40] = C['NOSE_BLK']
    draw_circle(grid, 32, 18, 2, C['CHEEK_PNK'])
    draw_circle(grid, 32, 46, 2, C['CHEEK_PNK'])
    # Earthenware honey pot hugged in paws
    draw_ellipse(grid, 48, 32, 10, 14, C['POT_CLAY'])
    # Dripping golden honey
    draw_ellipse(grid, 42, 32, 4, 10, C['HONEY_GLD'])
    grid[40:44, 28:36] = C['HONEY_LGT']
    # Bear paws
    draw_circle(grid, 46, 20, 4, C['BEAR_BRN'])
    draw_circle(grid, 46, 44, 4, C['BEAR_BRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 30. CHIBI DEER FAWN FLOWER (prod_cute_0030)
def draw_chibi_deer_fawn_flower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'MEADOW_DK': hex_to_rgba("#DCFCE7"),
        'FAWN_TAN':  hex_to_rgba("#D97706"),
        'FAWN_DK':   hex_to_rgba("#92400E"),
        'FAWN_WHT':  hex_to_rgba("#FFFFFF"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'FLOWER_RED':hex_to_rgba("#EF4444"),
        'FLOWER_YEL':hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['MEADOW_DK'])
    # Large doe ears perked sideways
    draw_ellipse(grid, 22, 16, 5, 9, C['FAWN_TAN'])
    draw_ellipse(grid, 22, 48, 5, 9, C['FAWN_TAN'])
    grid[22, 16] = C['FAWN_WHT']
    grid[22, 48] = C['FAWN_WHT']
    # Sweet fawn head
    draw_circle(grid, 28, 32, 13, C['FAWN_TAN'])
    # White muzzle and white forehead spots
    draw_ellipse(grid, 34, 32, 5, 7, C['FAWN_WHT'])
    grid[32, 32] = C['EYE_BLK']
    grid[20, 30] = C['FAWN_WHT']
    grid[20, 34] = C['FAWN_WHT']
    # Big sparkling deer eyes
    draw_circle(grid, 26, 24, 3, C['EYE_BLK'])
    draw_circle(grid, 26, 40, 3, C['EYE_BLK'])
    grid[25, 23] = C['EYE_HI']
    grid[25, 39] = C['EYE_HI']
    draw_circle(grid, 32, 20, 2, C['CHEEK_PNK'])
    draw_circle(grid, 32, 44, 2, C['CHEEK_PNK'])
    # Wildflower tucked behind ear
    draw_circle(grid, 18, 22, 4, C['FLOWER_RED'])
    grid[18, 22] = C['FLOWER_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 31. CHIBI STRAWBERRY SHORTCAKE (prod_cute_0031)
def draw_chibi_strawberry_shortcake() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'PLATE_BG':  hex_to_rgba("#FEF2F2"),
        'SPONGE_GLD':hex_to_rgba("#FDE68A"),
        'CREAM_WHT': hex_to_rgba("#FFFFFF"),
        'CREAM_SHD': hex_to_rgba("#FED7AA"),
        'STRAW_RED': hex_to_rgba("#EF4444"),
        'STRAW_DK':  hex_to_rgba("#DC2626"),
        'LEAF_GRN':  hex_to_rgba("#22C55E"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['PLATE_BG'])
    # Layered slice of shortcake
    draw_triangle(grid, (26, 16), (26, 48), (52, 32), C['SPONGE_GLD'])
    # Whipped cream layer
    draw_triangle(grid, (30, 20), (30, 44), (50, 32), C['CREAM_WHT'])
    # Cute little chibi face on cake slice side
    grid[34, 26] = C['EYE_BLK']
    grid[34, 38] = C['EYE_BLK']
    draw_circle(grid, 36, 22, 2, C['CHEEK_PNK'])
    draw_circle(grid, 36, 42, 2, C['CHEEK_PNK'])
    # Big glossy strawberry topping on top
    draw_triangle(grid, (12, 32), (24, 24), (24, 40), C['STRAW_RED'])
    grid[20:24, 30:36] = C['STRAW_DK']
    grid[12, 30:34] = C['LEAF_GRN']
    apply_outline(grid, C['OUT'])
    return grid

# 32. CHIBI BOBA MILK TEA (prod_cute_0032)
def draw_chibi_boba_milk_tea() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'CAFE_BG':   hex_to_rgba("#FEF3C7"),
        'CUP_LID':   hex_to_rgba("#93C5FD"),
        'STRAW_PURP':hex_to_rgba("#A855F7"),
        'TEA_MILK':  hex_to_rgba("#FDE68A"),
        'TEA_DK':    hex_to_rgba("#D97706"),
        'BOBA_PEARL':hex_to_rgba("#18181B"),
        'BOBA_HI':   hex_to_rgba("#475569"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['CAFE_BG'])
    # Slanted wide boba straw
    draw_line(grid, 6, 24, 30, 34, C['STRAW_PURP'], 4)
    # Clear dome lid
    draw_ellipse(grid, 22, 32, 6, 16, C['CUP_LID'])
    # Tapered plastic cup with milk tea
    draw_rect(grid, 22, 18, 54, 46, C['TEA_MILK'])
    grid[42:54, 18:46] = C['TEA_DK']
    # Chewy tapioca boba pearls at base
    for r, c in [(46, 22), (48, 30), (46, 38), (50, 24), (51, 34), (50, 42)]:
        draw_circle(grid, r, c, 3, C['BOBA_PEARL'])
        grid[r-1, c-1] = C['BOBA_HI']
    # Chibi happy face on cup
    grid[30, 26] = C['EYE_BLK']
    grid[30, 38] = C['EYE_BLK']
    draw_circle(grid, 34, 22, 2, C['CHEEK_PNK'])
    draw_circle(grid, 34, 42, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 33. CHIBI RAINBOW CUPCAKE (prod_cute_0033)
def draw_chibi_rainbow_cupcake() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':        hex_to_rgba("#1C1917"),
        'BG_WALL':    hex_to_rgba("#FEF9C3"),
        'TABLE_WOOD': hex_to_rgba("#FED7AA"),
        'PLATE_WHT':  hex_to_rgba("#FFFFFF"),
        'WRAPPER_BLU':hex_to_rgba("#60A5FA"),
        'WRAPPER_DK': hex_to_rgba("#2563EB"),
        'SWIRL_PINK': hex_to_rgba("#F472B6"),
        'SWIRL_CYAN': hex_to_rgba("#67E8F9"),
        'SWIRL_YEL':  hex_to_rgba("#FDE047"),
        'SPRINKLE_R': hex_to_rgba("#EF4444"),
        'EYE_BLK':    hex_to_rgba("#09090B"),
        'CHEEK_PNK':  hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 44, 63, C['BG_WALL'])
    draw_rect(grid, 45, 0, 63, 63, C['TABLE_WOOD'])
    draw_ellipse(grid, 54, 32, 5, 25, C['PLATE_WHT'])
    # Pleated baking wrapper
    draw_rect(grid, 36, 18, 52, 46, C['WRAPPER_BLU'])
    for c in [22, 28, 34, 40]: draw_line(grid, 36, c, 52, c, C['WRAPPER_DK'], 1)
    # Rainbow frosting swirl dome
    draw_circle(grid, 28, 32, 14, C['SWIRL_PINK'])
    draw_circle(grid, 24, 32, 10, C['SWIRL_CYAN'])
    draw_circle(grid, 18, 32, 6, C['SWIRL_YEL'])
    # Happy face on wrapper
    grid[42, 26] = C['EYE_BLK']
    grid[42, 38] = C['EYE_BLK']
    draw_circle(grid, 44, 22, 2, C['CHEEK_PNK'])
    draw_circle(grid, 44, 42, 2, C['CHEEK_PNK'])
    # Rainbow sprinkles
    grid[22, 26] = C['SPRINKLE_R']
    grid[24, 38] = C['SPRINKLE_R']
    apply_outline(grid, C['OUT'])
    return grid

# 34. CHIBI KITTY DONUT (prod_cute_0034)
def draw_chibi_kitty_donut() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_MINT':   hex_to_rgba("#ECFDF5"),
        'DOUGH_GOLD':hex_to_rgba("#FBBF24"),
        'DOUGH_DK':  hex_to_rgba("#D97706"),
        'GLAZE_PINK':hex_to_rgba("#F472B6"),
        'GLAZE_LGT': hex_to_rgba("#FBCFE8"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'SPRINKLE_W':hex_to_rgba("#FFFFFF"),
        'SPRINKLE_B':hex_to_rgba("#38BDF8"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_MINT'])
    # Kitty ears on donut top
    draw_triangle(grid, (14, 20), (22, 16), (22, 28), C['DOUGH_GOLD'])
    draw_triangle(grid, (14, 44), (22, 36), (22, 48), C['DOUGH_GOLD'])
    grid[18:22, 20:24] = C['GLAZE_PINK']
    grid[18:22, 40:44] = C['GLAZE_PINK']
    # Round golden donut ring
    draw_ring(grid, 36, 32, 18, 8, C['DOUGH_GOLD'])
    # Strawberry pink dripping glaze on top half
    draw_ring(grid, 34, 32, 18, 7, C['GLAZE_PINK'])
    grid[20:26, 24:40] = C['GLAZE_LGT']
    # Cat face on donut
    grid[30, 24] = C['EYE_BLK']
    grid[30, 40] = C['EYE_BLK']
    grid[29, 23] = C['EYE_HI']
    grid[29, 39] = C['EYE_HI']
    grid[34, 32] = C['EYE_BLK']
    # Colorful sprinkles
    grid[24, 28] = C['SPRINKLE_W']
    grid[26, 36] = C['SPRINKLE_B']
    grid[38, 20] = C['SPRINKLE_W']
    apply_outline(grid, C['OUT'])
    return grid

# 35. CHIBI ICE CREAM CONE (prod_cute_0035)
def draw_chibi_ice_cream_cone() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_PALE':   hex_to_rgba("#FEF3C7"),
        'WAFFLE_DK': hex_to_rgba("#B45309"),
        'WAFFLE_M':  hex_to_rgba("#F59E0B"),
        'WAFFLE_L':  hex_to_rgba("#FDE68A"),
        'SCOOP_MINT':hex_to_rgba("#6EE7B7"),
        'SCOOP_DK':  hex_to_rgba("#10B981"),
        'SCOOP_PNK': hex_to_rgba("#F472B6"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#FB7185"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_PALE'])
    # Inverted waffle cone
    draw_triangle(grid, (36, 18), (36, 46), (58, 32), C['WAFFLE_M'])
    grid[38:46, 24:40] = C['WAFFLE_L']
    # Double scoops of mint & strawberry
    draw_circle(grid, 32, 32, 14, C['SCOOP_MINT'])
    draw_circle(grid, 18, 32, 11, C['SCOOP_PNK'])
    # Chibi happy face on mint scoop
    grid[30, 26] = C['EYE_BLK']
    grid[30, 38] = C['EYE_BLK']
    draw_circle(grid, 34, 22, 2, C['CHEEK_PNK'])
    draw_circle(grid, 34, 42, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 36. CHIBI TAIYAKI WAFFLE (prod_cute_0036)
def draw_chibi_taiyaki_waffle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_TEAL':   hex_to_rgba("#CCFBF1"),
        'FISH_GOLD': hex_to_rgba("#F59E0B"),
        'FISH_DK':   hex_to_rgba("#D97706"),
        'FISH_HI':   hex_to_rgba("#FDE047"),
        'BEAN_DK':   hex_to_rgba("#701A75"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'SCALE_LINE':hex_to_rgba("#B45309"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_TEAL'])
    # Fish-shaped Japanese waffle pastry
    draw_ellipse(grid, 32, 28, 16, 20, C['FISH_GOLD'])
    grid[22:42, 16:32] = C['FISH_HI']
    # Tail fin
    draw_triangle(grid, (32, 44), (20, 56), (44, 56), C['FISH_GOLD'])
    # Sweet red bean paste filling peeking at mouth
    draw_ellipse(grid, 32, 10, 4, 3, C['BEAN_DK'])
    # Big fish chibi eye
    draw_circle(grid, 28, 20, 4, C['EYE_BLK'])
    grid[27, 19] = C['EYE_HI']
    draw_circle(grid, 34, 18, 2, C['CHEEK_PNK'])
    # Waffle scale pattern lines
    draw_line(grid, 26, 32, 38, 32, C['SCALE_LINE'], 1)
    draw_line(grid, 24, 38, 40, 38, C['SCALE_LINE'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 37. CHIBI MARSHMALLOW COCOA (prod_cute_0037)
def draw_chibi_marshmallow_cocoa() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'TABLE_BG':  hex_to_rgba("#FEF3C7"),
        'MUG_RED':   hex_to_rgba("#EF4444"),
        'MUG_DK':    hex_to_rgba("#B91C1C"),
        'COCOA_BRN': hex_to_rgba("#78350F"),
        'MALLOW_WHT':hex_to_rgba("#FFFFFF"),
        'MALLOW_SHD':hex_to_rgba("#E2E8F0"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'STEAM_CYAN':hex_to_rgba("#A5F3FC"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['TABLE_BG'])
    # Red ceramic mug
    draw_rect(grid, 32, 16, 56, 48, C['MUG_RED'])
    grid[32:56, 42:48] = C['MUG_DK']
    draw_ring(grid, 44, 52, 6, 2, C['MUG_RED'])
    # Hot cocoa surface
    draw_ellipse(grid, 32, 32, 4, 16, C['COCOA_BRN'])
    # Chubby smiling marshmallow floating
    draw_rect(grid, 20, 24, 32, 40, C['MALLOW_WHT'])
    grid[28:32, 24:40] = C['MALLOW_SHD']
    grid[24, 28] = C['EYE_BLK']
    grid[24, 36] = C['EYE_BLK']
    draw_circle(grid, 26, 26, 1, C['CHEEK_PNK'])
    draw_circle(grid, 26, 38, 1, C['CHEEK_PNK'])
    # Floating steam wisps
    grid[12, 28] = C['STEAM_CYAN']
    grid[10, 36] = C['STEAM_CYAN']
    apply_outline(grid, C['OUT'])
    return grid

# 38. CHIBI ONIGIRI RICE BALL (prod_cute_0038)
def draw_chibi_onigiri_rice_ball() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'BAMBOO_MAT':hex_to_rgba("#FEF9C3"),
        'RICE_WHT':  hex_to_rgba("#FFFFFF"),
        'RICE_SHD':  hex_to_rgba("#E2E8F0"),
        'NORI_BLK':  hex_to_rgba("#18181B"),
        'NORI_DK':   hex_to_rgba("#27272A"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'UME_RED':   hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BAMBOO_MAT'])
    # Triangular molded white rice ball
    draw_triangle(grid, (14, 32), (48, 14), (48, 50), C['RICE_WHT'])
    grid[38:48, 18:46] = C['RICE_SHD']
    # Black nori seaweed wrap at bottom
    draw_rect(grid, 34, 24, 48, 40, C['NORI_BLK'])
    grid[34:40, 26:38] = C['NORI_DK']
    # Cute smiling chibi eyes on rice
    draw_circle(grid, 28, 24, 2, C['EYE_BLK'])
    draw_circle(grid, 28, 40, 2, C['EYE_BLK'])
    grid[27, 23] = C['EYE_HI']
    grid[27, 39] = C['EYE_HI']
    draw_circle(grid, 32, 20, 2, C['CHEEK_PNK'])
    draw_circle(grid, 32, 44, 2, C['CHEEK_PNK'])
    # Pickled plum umeboshi center
    grid[24, 32] = C['UME_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 39. CHIBI PUDDING CUSTARD (prod_cute_0039)
def draw_chibi_pudding_custard() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'PLATE_BG':  hex_to_rgba("#EFF6FF"),
        'CUSTARD_YEL':hex_to_rgba("#FEF08A"),
        'CUSTARD_DK': hex_to_rgba("#FDE047"),
        'CARAMEL_DK': hex_to_rgba("#78350F"),
        'CARAMEL_M':  hex_to_rgba("#B45309"),
        'CHERRY_RED': hex_to_rgba("#DC2626"),
        'CHERRY_HI':  hex_to_rgba("#F87171"),
        'EYE_BLK':    hex_to_rgba("#09090B"),
        'CHEEK_PNK':  hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['PLATE_BG'])
    # Trapezoidal flan custard pudding
    draw_triangle(grid, (24, 18), (24, 46), (52, 12), C['CUSTARD_YEL'])
    draw_triangle(grid, (24, 46), (52, 12), (52, 52), C['CUSTARD_YEL'])
    grid[40:52, 38:50] = C['CUSTARD_DK']
    # Melted caramel glaze dripping on top
    draw_ellipse(grid, 24, 32, 4, 14, C['CARAMEL_M'])
    grid[22:25, 20:44] = C['CARAMEL_DK']
    # Maraschino cherry on top
    draw_circle(grid, 14, 32, 5, C['CHERRY_RED'])
    grid[12, 31] = C['CHERRY_HI']
    # Happy wobbling chibi eyes
    grid[36, 26] = C['EYE_BLK']
    grid[36, 38] = C['EYE_BLK']
    draw_circle(grid, 40, 22, 2, C['CHEEK_PNK'])
    draw_circle(grid, 40, 42, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 40. CHIBI FORTUNE COOKIE (prod_cute_0040)
def draw_chibi_fortune_cookie() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SILK_BG':   hex_to_rgba("#FDF2F8"),
        'COOKIE_GOLD':hex_to_rgba("#FBBF24"),
        'COOKIE_DK':  hex_to_rgba("#D97706"),
        'COOKIE_LGT': hex_to_rgba("#FEF3C7"),
        'PAPER_WHT':  hex_to_rgba("#FFFFFF"),
        'PAPER_TXT':  hex_to_rgba("#DC2626"),
        'EYE_BLK':    hex_to_rgba("#09090B"),
        'CHEEK_PNK':  hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SILK_BG'])
    # Fortune paper slip extending out
    draw_rect(grid, 16, 26, 26, 56, C['PAPER_WHT'])
    grid[19:23, 30:52] = C['PAPER_TXT']
    # Golden crescent folded fortune cookie
    draw_ellipse(grid, 36, 32, 14, 20, C['COOKIE_GOLD'])
    # Fold indentation
    draw_circle(grid, 34, 32, 6, C['COOKIE_DK'])
    grid[26:42, 16:26] = C['COOKIE_LGT']
    # Chibi happy face on cookie curve
    grid[32, 22] = C['EYE_BLK']
    grid[32, 42] = C['EYE_BLK']
    draw_circle(grid, 36, 18, 2, C['CHEEK_PNK'])
    draw_circle(grid, 36, 46, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 41. CHIBI CLOUD RAINBOW (prod_cute_0041)
def draw_chibi_cloud_rainbow() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A30"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'RAIN_RED':  hex_to_rgba("#EF4444"),
        'RAIN_ORNG': hex_to_rgba("#F97316"),
        'RAIN_YEL':  hex_to_rgba("#FACC15"),
        'RAIN_GRN':  hex_to_rgba("#22C55E"),
        'RAIN_BLU':  hex_to_rgba("#3B82F6"),
        'CLOUD_WHT': hex_to_rgba("#FFFFFF"),
        'CLOUD_SHD': hex_to_rgba("#E0F2FE"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    # Rainbow arches across top
    for r, col in [(12, C['RAIN_RED']), (15, C['RAIN_ORNG']), (18, C['RAIN_YEL']), (21, C['RAIN_GRN']), (24, C['RAIN_BLU'])]:
        draw_line(grid, r, 0, r, 63, col, 2)
    # Fluffy white cumulus cloud in foreground
    draw_circle(grid, 36, 32, 14, C['CLOUD_WHT'])
    draw_circle(grid, 40, 20, 11, C['CLOUD_WHT'])
    draw_circle(grid, 40, 44, 11, C['CLOUD_WHT'])
    grid[46:52, 16:48] = C['CLOUD_SHD']
    # Smiling chibi face on cloud
    grid[34, 26] = C['EYE_BLK']
    grid[34, 38] = C['EYE_BLK']
    draw_circle(grid, 38, 20, 2, C['CHEEK_PNK'])
    draw_circle(grid, 38, 44, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 42. CHIBI HAPPY SUN SUNFLOWER (prod_cute_0042)
def draw_chibi_happy_sun_sunflower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_CYAN':  hex_to_rgba("#E0F2FE"),
        'RAY_ORNG':  hex_to_rgba("#F97316"),
        'SUN_GOLD':  hex_to_rgba("#FACC15"),
        'SUN_HI':    hex_to_rgba("#FEF08A"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
        'MOUTH_RED': hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_CYAN'])
    # Radiating sunflower triangular petals
    for angle in [0, 45, 90, 135, 180, 225, 270, 315]:
        rad = np.radians(angle)
        r = int(32 + 20 * np.sin(rad))
        c = int(32 + 20 * np.cos(rad))
        draw_circle(grid, r, c, 6, C['RAY_ORNG'])
    # Radiant smiling golden sun circle
    draw_circle(grid, 32, 32, 16, C['SUN_GOLD'])
    grid[20:30, 24:40] = C['SUN_HI']
    # Cheerful sparkling anime eyes
    draw_circle(grid, 28, 26, 3, C['EYE_BLK'])
    draw_circle(grid, 28, 38, 3, C['EYE_BLK'])
    grid[27, 25] = C['EYE_HI']
    grid[27, 37] = C['EYE_HI']
    draw_circle(grid, 34, 20, 3, C['CHEEK_PNK'])
    draw_circle(grid, 34, 44, 3, C['CHEEK_PNK'])
    grid[35, 31:34] = C['MOUTH_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 43. CHIBI MOON STAR PAJAMAS (prod_cute_0043)
def draw_chibi_moon_star_pajamas() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'COSMIC_DK': hex_to_rgba("#1E1B4B"),
        'MOON_YEL':  hex_to_rgba("#FEF08A"),
        'MOON_DK':   hex_to_rgba("#FDE047"),
        'CAP_PURP':  hex_to_rgba("#7E22CE"),
        'CAP_LGT':   hex_to_rgba("#C084FC"),
        'STAR_GOLD': hex_to_rgba("#F59E0B"),
        'STAR_HI':   hex_to_rgba("#FFFFFF"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['COSMIC_DK'])
    # Crescent smiling sleepy moon
    draw_circle(grid, 34, 30, 18, C['MOON_YEL'])
    draw_circle(grid, 32, 38, 16, C['COSMIC_DK'])
    # Sleepy eyes on moon curve
    grid[30, 24] = C['EYE_BLK']
    draw_circle(grid, 34, 22, 2, C['CHEEK_PNK'])
    # Purple striped nightcap on moon tip
    draw_triangle(grid, (12, 18), (22, 14), (22, 30), C['CAP_PURP'])
    grid[14:18, 16:26] = C['CAP_LGT']
    # Little friend star floating beside
    draw_circle(grid, 42, 46, 6, C['STAR_GOLD'])
    grid[41, 45] = C['STAR_HI']
    grid[42, 44] = C['EYE_BLK']
    grid[42, 48] = C['EYE_BLK']
    apply_outline(grid, C['OUT'])
    return grid

# 44. CHIBI CACTUS IN MUG (prod_cute_0044)
def draw_chibi_cactus_mug() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'DESERT_PALE':hex_to_rgba("#FEF3C7"),
        'MUG_TEAL':  hex_to_rgba("#14B8A6"),
        'MUG_DK':    hex_to_rgba("#0F766E"),
        'SOIL_BRN':  hex_to_rgba("#78350F"),
        'CACTUS_GRN':hex_to_rgba("#22C55E"),
        'CACTUS_DK': hex_to_rgba("#15803D"),
        'FLOWER_PINK':hex_to_rgba("#EC4899"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DESERT_PALE'])
    # Ceramic coffee mug pot
    draw_rect(grid, 36, 20, 56, 44, C['MUG_TEAL'])
    grid[36:56, 38:44] = C['MUG_DK']
    draw_ring(grid, 46, 48, 5, 2, C['MUG_TEAL'])
    # Potting soil
    draw_ellipse(grid, 36, 32, 4, 12, C['SOIL_BRN'])
    # Chubby green round cactus
    draw_ellipse(grid, 24, 32, 14, 10, C['CACTUS_GRN'])
    grid[14:34, 28:32] = C['CACTUS_DK']
    # Pink blossoming cactus flower on top
    draw_circle(grid, 10, 32, 5, C['FLOWER_PINK'])
    # Happy face on cactus
    grid[22, 28] = C['EYE_BLK']
    grid[22, 36] = C['EYE_BLK']
    draw_circle(grid, 26, 24, 2, C['CHEEK_PNK'])
    draw_circle(grid, 26, 40, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 45. CHIBI MUSHROOM SPROUT (prod_cute_0045)
def draw_chibi_mushroom_sprout() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#064E3B"),
        'MOSS_BG':   hex_to_rgba("#DCFCE7"),
        'CAP_RED':   hex_to_rgba("#EF4444"),
        'CAP_DK':    hex_to_rgba("#B91C1C"),
        'DOT_WHT':   hex_to_rgba("#FFFFFF"),
        'STEM_CREAM':hex_to_rgba("#FEF9C3"),
        'SPROUT_GRN':hex_to_rgba("#22C55E"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['MOSS_BG'])
    # Chubby white mushroom stem
    draw_ellipse(grid, 40, 32, 12, 10, C['STEM_CREAM'])
    # Broad red cap with white polka dots
    draw_circle(grid, 26, 32, 15, C['CAP_RED'])
    grid[26:34, 18:46] = C['CAP_DK']
    grid[18, 26] = C['DOT_WHT']
    grid[18, 38] = C['DOT_WHT']
    grid[24, 32] = C['DOT_WHT']
    # Little green seedling sprout on top of cap
    draw_ellipse(grid, 10, 30, 3, 2, C['SPROUT_GRN'])
    draw_ellipse(grid, 10, 34, 3, 2, C['SPROUT_GRN'])
    # Cute face on mushroom stem
    grid[38, 28] = C['EYE_BLK']
    grid[38, 36] = C['EYE_BLK']
    draw_circle(grid, 42, 24, 2, C['CHEEK_PNK'])
    draw_circle(grid, 42, 40, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 46. CHIBI SUCCULENT TEACUP (prod_cute_0046)
def draw_chibi_succulent_teacup() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_PALE':   hex_to_rgba("#FEF2F2"),
        'CORD_TAN':  hex_to_rgba("#B45309"),
        'GLASS_RIM': hex_to_rgba("#38BDF8"),
        'GLASS_HI':  hex_to_rgba("#FFFFFF"),
        'SOIL_BRN':  hex_to_rgba("#78350F"),
        'PEBBLE_WHT':hex_to_rgba("#E2E8F0"),
        'SUCC_TEAL': hex_to_rgba("#2DD4BF"),
        'SUCC_DK':   hex_to_rgba("#0F766E"),
        'SUCC_TIP':  hex_to_rgba("#FB7185"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_ROSE':hex_to_rgba("#FDA4AF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_PALE'])
    # Hanging macrame cord from top
    draw_line(grid, 0, 32, 16, 32, C['CORD_TAN'], 2)
    # Glass terrarium hanging bubble globe
    draw_circle(grid, 36, 32, 18, C['GLASS_RIM'])
    grid[20:50, 16:48] = np.where(grid[20:50, 16:48] == C['GLASS_RIM'], C['BG_PALE'], grid[20:50, 16:48])
    # Drainage pebbles and soil layers at bottom of sphere
    draw_ellipse(grid, 48, 32, 6, 14, C['PEBBLE_WHT'])
    draw_ellipse(grid, 44, 32, 5, 14, C['SOIL_BRN'])
    # Rosette succulent nestled inside
    for r, c in [(36, 32), (32, 26), (32, 38), (28, 32), (36, 24), (36, 40)]:
        draw_circle(grid, r, c, 5, C['SUCC_TEAL'])
        grid[r, c] = C['SUCC_DK']
        grid[r-2:r, c-1:c+2] = C['SUCC_TIP']
    # Smiling chibi face on front of glass
    grid[38, 28] = C['EYE_BLK']
    grid[38, 36] = C['EYE_BLK']
    draw_circle(grid, 40, 24, 1, C['CHEEK_ROSE'])
    draw_circle(grid, 40, 40, 1, C['CHEEK_ROSE'])
    # Glass reflection highlight arc
    draw_line(grid, 22, 22, 30, 16, C['GLASS_HI'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 47. CHIBI FLOWER POT DAISY (prod_cute_0047)
def draw_chibi_flower_pot_daisy() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_PALE':  hex_to_rgba("#E0F2FE"),
        'POT_TERRA': hex_to_rgba("#EA580C"),
        'POT_DK':    hex_to_rgba("#C2410C"),
        'STEM_GRN':  hex_to_rgba("#16A34A"),
        'PETAL_WHT': hex_to_rgba("#FFFFFF"),
        'PETAL_SHD': hex_to_rgba("#CBD5E1"),
        'FLOWER_GLD':hex_to_rgba("#FACC15"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_PALE'])
    # Terracotta flower pot
    draw_rect(grid, 40, 20, 58, 44, C['POT_TERRA'])
    grid[40:58, 38:44] = C['POT_DK']
    draw_rect(grid, 36, 18, 42, 46, C['POT_TERRA'])
    # Green stem
    draw_line(grid, 22, 32, 38, 32, C['STEM_GRN'], 3)
    # White daisy petals radiating
    for angle in [0, 45, 90, 135, 180, 225, 270, 315]:
        rad = np.radians(angle)
        r = int(20 + 10 * np.sin(rad))
        c = int(32 + 10 * np.cos(rad))
        draw_circle(grid, r, c, 4, C['PETAL_WHT'])
    # Center golden happy flower face
    draw_circle(grid, 20, 32, 7, C['FLOWER_GLD'])
    grid[18, 29] = C['EYE_BLK']
    grid[18, 35] = C['EYE_BLK']
    draw_circle(grid, 22, 26, 1, C['CHEEK_PNK'])
    draw_circle(grid, 22, 38, 1, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 48. CHIBI ACORN FOREST (prod_cute_0048)
def draw_chibi_acorn_forest() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'BG_GOLD':   hex_to_rgba("#FEF9C3"),
        'CAP_DK':    hex_to_rgba("#451A03"),
        'CAP_M':     hex_to_rgba("#78350F"),
        'NUT_GOLD':  hex_to_rgba("#D97706"),
        'NUT_HI':    hex_to_rgba("#FBBF24"),
        'LEAF_GRN':  hex_to_rgba("#16A34A"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_GOLD'])
    # Oak leaf resting behind
    draw_triangle(grid, (14, 18), (14, 46), (36, 32), C['LEAF_GRN'])
    # Textured crosshatched acorn cap
    draw_ellipse(grid, 26, 32, 8, 16, C['CAP_M'])
    grid[20:24, 24:40] = C['CAP_DK']
    # Little stem handle
    draw_line(grid, 18, 32, 12, 36, C['CAP_DK'], 2)
    # Smooth glossy acorn nut body
    draw_ellipse(grid, 38, 32, 14, 14, C['NUT_GOLD'])
    grid[30:44, 22:32] = C['NUT_HI']
    # Chibi big eyes on acorn body
    draw_circle(grid, 36, 26, 3, C['EYE_BLK'])
    draw_circle(grid, 36, 38, 3, C['EYE_BLK'])
    grid[35, 25] = C['EYE_HI']
    grid[35, 37] = C['EYE_HI']
    draw_circle(grid, 40, 22, 2, C['CHEEK_PNK'])
    draw_circle(grid, 40, 42, 2, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 49. CHIBI CHERRY BLOSSOM PETALS (prod_cute_0049)
def draw_chibi_cherry_blossom_petals() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SPRING_SKY':hex_to_rgba("#F0FDF4"),
        'PETAL_PINK':hex_to_rgba("#FBCFE8"),
        'PETAL_DK':  hex_to_rgba("#F472B6"),
        'CENTER_RED':hex_to_rgba("#FB7185"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'EYE_HI':    hex_to_rgba("#FFFFFF"),
        'CHEEK_PNK': hex_to_rgba("#F43F5E"),
        'FALL_PETAL':hex_to_rgba("#FBCFE8"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SPRING_SKY'])
    # Drifting floating sakura petals
    draw_ellipse(grid, 12, 16, 4, 2, C['FALL_PETAL'])
    draw_ellipse(grid, 52, 48, 4, 2, C['FALL_PETAL'])
    # 5 notched cherry blossom sakura petals
    for angle in [0, 72, 144, 216, 288]:
        rad = np.radians(angle)
        r = int(32 + 14 * np.sin(rad))
        c = int(32 + 14 * np.cos(rad))
        draw_circle(grid, r, c, 8, C['PETAL_PINK'])
    # Rosy pink flower center
    draw_circle(grid, 32, 32, 10, C['PETAL_DK'])
    draw_circle(grid, 32, 32, 5, C['CENTER_RED'])
    # Sweet anime face in center
    draw_circle(grid, 30, 28, 2, C['EYE_BLK'])
    draw_circle(grid, 30, 36, 2, C['EYE_BLK'])
    grid[29, 27] = C['EYE_HI']
    grid[29, 35] = C['EYE_HI']
    draw_circle(grid, 34, 26, 1, C['CHEEK_PNK'])
    draw_circle(grid, 34, 38, 1, C['CHEEK_PNK'])
    apply_outline(grid, C['OUT'])
    return grid

# 50. CHIBI STAR WAND RIBBON (prod_cute_0050)
def draw_chibi_star_wand_ribbon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E1B4B"),
        'MAGIC_BG':  hex_to_rgba("#FDF4FF"),
        'WAND_GOLD': hex_to_rgba("#F59E0B"),
        'WAND_HI':   hex_to_rgba("#FEF08A"),
        'STAR_YEL':  hex_to_rgba("#FDE047"),
        'STAR_GLD':  hex_to_rgba("#FACC15"),
        'RIBBON_PNK':hex_to_rgba("#F472B6"),
        'RIBBON_DK': hex_to_rgba("#DB2777"),
        'EYE_BLK':   hex_to_rgba("#09090B"),
        'CHEEK_PNK': hex_to_rgba("#FB7185"),
        'SPARKLE':   hex_to_rgba("#C084FC"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['MAGIC_BG'])
    # Slanted gold magical girl wand rod
    draw_line(grid, 26, 26, 58, 48, C['WAND_GOLD'], 3)
    grid[30:56, 30:46] = np.where(grid[30:56, 30:46] == C['WAND_GOLD'], C['WAND_HI'], grid[30:56, 30:46])
    # Fluttering pink satin bow ribbon
    draw_circle(grid, 28, 24, 6, C['RIBBON_PNK'])
    draw_circle(grid, 34, 30, 6, C['RIBBON_PNK'])
    grid[30, 26] = C['RIBBON_DK']
    # Five-pointed happy star topper
    draw_circle(grid, 18, 18, 12, C['STAR_GLD'])
    grid[12:22, 12:22] = C['STAR_YEL']
    # Big sparkling cute anime eyes on star
    draw_circle(grid, 16, 14, 2, C['EYE_BLK'])
    draw_circle(grid, 16, 22, 2, C['EYE_BLK'])
    draw_circle(grid, 20, 12, 2, C['CHEEK_PNK'])
    draw_circle(grid, 20, 24, 2, C['CHEEK_PNK'])
    # Magic fairy sparkles
    grid[8, 38] = C['SPARKLE']
    grid[42, 14] = C['SPARKLE']
    apply_outline(grid, C['OUT'])
    return grid

CUTE_B2_ARTWORKS = [
    ("prod_cute_0011", "Chibi Panda with Bamboo",      "cute", draw_chibi_panda_bamboo),
    ("prod_cute_0012", "Chibi Kitten with Yarn",       "cute", draw_chibi_kitten_yarn),
    ("prod_cute_0013", "Chibi Shiba Inu Hat",          "cute", draw_chibi_shiba_hat),
    ("prod_cute_0014", "Chibi Bunny in Teacup",        "cute", draw_chibi_bunny_teacup),
    ("prod_cute_0015", "Chibi Hamster Strawberry",     "cute", draw_chibi_hamster_strawberry),
    ("prod_cute_0016", "Chibi Baby Otter Clam",        "cute", draw_chibi_baby_otter_clam),
    ("prod_cute_0017", "Chibi Penguin Icecream",       "cute", draw_chibi_penguin_icecream),
    ("prod_cute_0018", "Chibi Fox Cub Leaves",         "cute", draw_chibi_fox_cub_leaves),
    ("prod_cute_0019", "Chibi Koala Eucalyptus",       "cute", draw_chibi_koala_eucalyptus),
    ("prod_cute_0020", "Chibi Sloth on Branch",        "cute", draw_chibi_sloth_branch),
    ("prod_cute_0021", "Chibi Corgi Loaf",             "cute", draw_chibi_corgi_loaf),
    ("prod_cute_0022", "Chibi Axolotl Bubble",         "cute", draw_chibi_axolotl_bubble),
    ("prod_cute_0023", "Chibi Seal Pup Snow",          "cute", draw_chibi_seal_pup_snow),
    ("prod_cute_0024", "Chibi Hedgehog Apple",         "cute", draw_chibi_hedgehog_apple),
    ("prod_cute_0025", "Chibi Red Panda Apple",        "cute", draw_chibi_red_panda_apple),
    ("prod_cute_0026", "Chibi Duckling Raincoat",      "cute", draw_chibi_duckling_raincoat),
    ("prod_cute_0027", "Chibi Frog Raindrop Leaf",     "cute", draw_chibi_frog_raindrop_leaf),
    ("prod_cute_0028", "Chibi Owl Nightcap",           "cute", draw_chibi_owl_nightcap),
    ("prod_cute_0029", "Chibi Bear Honey Pot",         "cute", draw_chibi_bear_honey_pot),
    ("prod_cute_0030", "Chibi Deer Fawn Flower",       "cute", draw_chibi_deer_fawn_flower),
    ("prod_cute_0031", "Chibi Strawberry Shortcake",   "cute", draw_chibi_strawberry_shortcake),
    ("prod_cute_0032", "Chibi Boba Milk Tea",          "cute", draw_chibi_boba_milk_tea),
    ("prod_cute_0033", "Chibi Rainbow Cupcake",        "cute", draw_chibi_rainbow_cupcake),
    ("prod_cute_0034", "Chibi Kitty Donut",            "cute", draw_chibi_kitty_donut),
    ("prod_cute_0035", "Chibi Ice Cream Cone",         "cute", draw_chibi_ice_cream_cone),
    ("prod_cute_0036", "Chibi Taiyaki Waffle",         "cute", draw_chibi_taiyaki_waffle),
    ("prod_cute_0037", "Chibi Marshmallow Cocoa",      "cute", draw_chibi_marshmallow_cocoa),
    ("prod_cute_0038", "Chibi Onigiri Rice Ball",      "cute", draw_chibi_onigiri_rice_ball),
    ("prod_cute_0039", "Chibi Pudding Custard",        "cute", draw_chibi_pudding_custard),
    ("prod_cute_0040", "Chibi Fortune Cookie",         "cute", draw_chibi_fortune_cookie),
    ("prod_cute_0041", "Chibi Cloud Rainbow",          "cute", draw_chibi_cloud_rainbow),
    ("prod_cute_0042", "Chibi Happy Sun Sunflower",    "cute", draw_chibi_happy_sun_sunflower),
    ("prod_cute_0043", "Chibi Moon Star Pajamas",      "cute", draw_chibi_moon_star_pajamas),
    ("prod_cute_0044", "Chibi Cactus in Mug",          "cute", draw_chibi_cactus_mug),
    ("prod_cute_0045", "Chibi Mushroom Sprout",        "cute", draw_chibi_mushroom_sprout),
    ("prod_cute_0046", "Chibi Succulent Teacup",       "cute", draw_chibi_succulent_teacup),
    ("prod_cute_0047", "Chibi Flower Pot Daisy",       "cute", draw_chibi_flower_pot_daisy),
    ("prod_cute_0048", "Chibi Acorn Forest",           "cute", draw_chibi_acorn_forest),
    ("prod_cute_0049", "Chibi Cherry Blossom Petals",  "cute", draw_chibi_cherry_blossom_petals),
    ("prod_cute_0050", "Chibi Star Wand Ribbon",       "cute", draw_chibi_star_wand_ribbon),
]
