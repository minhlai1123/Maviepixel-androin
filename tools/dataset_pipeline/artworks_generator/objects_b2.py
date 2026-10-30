"""
Production Pixel Artworks Generator - Batch 2: Objects
Contains 40 production artworks for 'objects' category (prod_objects_0011 -> 0050).
Palette sweet spot: 10-16 distinct colors.
Resolution: 64x64 RGBA.
Crisp silhouettes, distinct pixel-art shapes with apply_outline.
"""

import numpy as np
from .common import (
    hex_to_rgba, draw_rect, draw_circle, draw_ellipse,
    draw_line, draw_triangle, draw_ring, apply_outline
)

# 11. GRAMOPHONE HORN (prod_objects_0011)
def draw_gramophone_horn() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'ROOM_DK':   hex_to_rgba("#27272A"),
        'WOOD_DK':   hex_to_rgba("#451A03"),
        'WOOD_M':    hex_to_rgba("#78350F"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'BRASS_SHN': hex_to_rgba("#FEF08A"),
        'VINYL_BLK': hex_to_rgba("#09090B"),
        'LABEL_RED': hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ROOM_DK'])
    # Polished mahogany wooden speaker cabinet box
    draw_rect(grid, 42, 16, 58, 48, C['WOOD_M'])
    grid[42:58, 42:48] = C['WOOD_DK']
    # Black spinning vinyl turntable platter
    draw_ellipse(grid, 40, 32, 4, 14, C['VINYL_BLK'])
    grid[40, 32] = C['LABEL_RED']
    # Curving brass tone arm
    draw_line(grid, 34, 38, 40, 34, C['BRASS_M'], 2)
    # Huge fluted flower morning-glory brass horn
    draw_triangle(grid, (12, 14), (32, 10), (36, 38), C['BRASS_M'])
    draw_ellipse(grid, 18, 16, 12, 8, C['BRASS_HI'])
    grid[12:24, 14:18] = C['BRASS_SHN']
    grid[22:36, 26:38] = C['BRASS_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 12. VINTAGE SEWING MACHINE (prod_objects_0012)
def draw_vintage_sewing_machine() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'TABLE_BG':  hex_to_rgba("#FEF3C7"),
        'WOOD_DK':   hex_to_rgba("#78350F"),
        'CAST_BLK':  hex_to_rgba("#09090B"),
        'CAST_HI':   hex_to_rgba("#3F3F46"),
        'GOLD_FIL':  hex_to_rgba("#F59E0B"),
        'WHEEL_SILV':hex_to_rgba("#CBD5E1"),
        'NEEDLE_STL':hex_to_rgba("#F8FAFC"),
        'THREAD_RED':hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['TABLE_BG'])
    # Wooden work table base
    draw_rect(grid, 48, 10, 56, 54, C['WOOD_DK'])
    # Cast iron sewing machine body & overarm
    draw_rect(grid, 42, 14, 48, 50, C['CAST_BLK'])
    draw_rect(grid, 22, 40, 42, 48, C['CAST_BLK']) # Right vertical column
    draw_rect(grid, 22, 20, 28, 44, C['CAST_BLK']) # Horizontal cantilever arm
    grid[22:24, 22:42] = C['CAST_HI']
    # Gold filigree decorative floral scrollwork
    draw_line(grid, 25, 24, 25, 38, C['GOLD_FIL'], 1)
    # Hand balance wheel on right
    draw_ellipse(grid, 30, 50, 8, 3, C['WHEEL_SILV'])
    # Needle bar & presser foot on left
    draw_line(grid, 28, 22, 42, 22, C['NEEDLE_STL'], 2)
    # Spool of red thread on top pin
    draw_rect(grid, 16, 36, 22, 40, C['THREAD_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 13. TYPEWRITER ANTIQUE (prod_objects_0013)
def draw_typewriter_antique() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'DESK_DK':   hex_to_rgba("#334155"),
        'BODY_M':    hex_to_rgba("#1E293B"),
        'BODY_DK':   hex_to_rgba("#0F172A"),
        'PLATEN_BLK':hex_to_rgba("#18181B"),
        'PAPER_WHT': hex_to_rgba("#FFFFFF"),
        'PAPER_TXT': hex_to_rgba("#64748B"),
        'KEY_CHROME':hex_to_rgba("#E2E8F0"),
        'KEY_CAP':   hex_to_rgba("#475569"),
        'RIBBON_RED':hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DESK_DK'])
    # Sheet of paper inserted in platen roller
    draw_rect(grid, 10, 22, 28, 42, C['PAPER_WHT'])
    for r in [14, 18, 22]: draw_line(grid, r, 24, r, 40, C['PAPER_TXT'], 1)
    # Rubber platen roller carriage
    draw_rect(grid, 24, 14, 30, 50, C['PLATEN_BLK'])
    # Slanted metal body chassis
    draw_rect(grid, 30, 16, 54, 48, C['BODY_M'])
    grid[44:54, 16:48] = C['BODY_DK']
    # Typebar basket & red ribbon spool
    draw_circle(grid, 34, 24, 3, C['RIBBON_RED'])
    draw_circle(grid, 34, 40, 3, C['RIBBON_RED'])
    # Tiered circular keyboard buttons
    for r in [40, 44, 48]:
        for c in [22, 27, 32, 37, 42]:
            grid[r, c] = C['KEY_CHROME']
            grid[r+1, c] = C['KEY_CAP']
    apply_outline(grid, C['OUT'])
    return grid

# 14. POCKET WATCH GOLD (prod_objects_0014)
def draw_pocket_watch_gold() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'VELVET_DK': hex_to_rgba("#1E1B4B"),
        'GOLD_DK':   hex_to_rgba("#92400E"),
        'GOLD_M':    hex_to_rgba("#D97706"),
        'GOLD_HI':   hex_to_rgba("#FBBF24"),
        'DIAL_WHT':  hex_to_rgba("#FEF3C7"),
        'HAND_BLK':  hex_to_rgba("#09090B"),
        'CHAIN_GLD': hex_to_rgba("#FDE047"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['VELVET_DK'])
    # Gold fob chain looped at top
    draw_ring(grid, 12, 32, 5, 2, C['GOLD_HI'])
    draw_line(grid, 8, 32, 4, 44, C['CHAIN_GLD'], 2)
    # Circular gold case & bezel
    draw_circle(grid, 36, 32, 22, C['GOLD_M'])
    grid[18:24, 24:40] = C['GOLD_HI']
    grid[48:58, 24:40] = C['GOLD_DK']
    # Enamel white watch face dial
    draw_circle(grid, 36, 32, 16, C['DIAL_WHT'])
    # Roman numeral hour marks
    grid[22, 32] = C['HAND_BLK'] # 12
    grid[50, 32] = C['HAND_BLK'] # 6
    grid[36, 18] = C['HAND_BLK'] # 9
    grid[36, 46] = C['HAND_BLK'] # 3
    # Hour & minute hands
    draw_line(grid, 36, 32, 28, 32, C['HAND_BLK'], 2)
    draw_line(grid, 36, 32, 36, 40, C['HAND_BLK'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 15. TELESCOPE BRASS (prod_objects_0015)
def draw_telescope_brass() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'OBSERV_DK': hex_to_rgba("#0F172A"),
        'LEGS_WOOD': hex_to_rgba("#78350F"),
        'LEGS_DK':   hex_to_rgba("#451A03"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'BRASS_GLW': hex_to_rgba("#FEF08A"),
        'LENS_CYAN': hex_to_rgba("#67E8F9"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['OBSERV_DK'])
    # Wooden surveyor tripod legs
    draw_line(grid, 34, 32, 60, 16, C['LEGS_WOOD'], 2)
    draw_line(grid, 34, 32, 60, 32, C['LEGS_DK'], 2)
    draw_line(grid, 34, 32, 60, 48, C['LEGS_WOOD'], 2)
    # Brass tripod mount collar
    draw_circle(grid, 34, 32, 4, C['BRASS_HI'])
    # Slanted tubular brass telescope barrel
    draw_line(grid, 38, 16, 18, 50, C['BRASS_M'], 6)
    draw_line(grid, 38, 16, 18, 50, C['BRASS_HI'], 2)
    # Wide objective lens housing at top-right
    draw_line(grid, 14, 46, 20, 54, C['BRASS_DK'], 3)
    grid[14:18, 48:52] = C['LENS_CYAN']
    # Eyepiece at bottom-left
    draw_line(grid, 36, 14, 42, 18, C['BRASS_DK'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 16. MICROSCOPE LAB (prod_objects_0016)
def draw_microscope_lab() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'LAB_BG':    hex_to_rgba("#F1F5F9"),
        'BASE_BLK':  hex_to_rgba("#1E293B"),
        'BASE_DK':   hex_to_rgba("#0F172A"),
        'ARM_WHITE': hex_to_rgba("#E2E8F0"),
        'ARM_SHD':   hex_to_rgba("#94A3B8"),
        'TURRET_SIL':hex_to_rgba("#CBD5E1"),
        'STAGE_BLK': hex_to_rgba("#334155"),
        'GLASS_BLU': hex_to_rgba("#38BDF8"),
        'FOCUS_KNOB':hex_to_rgba("#64748B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['LAB_BG'])
    # Horseshoe heavy cast base
    draw_ellipse(grid, 54, 32, 6, 18, C['BASE_BLK'])
    grid[54:58, 20:44] = C['BASE_DK']
    # Mechanical flat stage with glass specimen slide
    draw_rect(grid, 40, 22, 44, 42, C['STAGE_BLK'])
    grid[39, 28:36] = C['GLASS_BLU']
    # Curved arm spine
    draw_rect(grid, 22, 38, 50, 44, C['ARM_WHITE'])
    grid[22:50, 42:45] = C['ARM_SHD']
    # Coarse/fine focus adjustment knobs
    draw_circle(grid, 36, 44, 4, C['FOCUS_KNOB'])
    # Slanted optical body tube & eyepiece
    draw_line(grid, 12, 28, 28, 36, C['ARM_WHITE'], 6)
    # Revolving nosepiece turret & objective lens
    draw_rect(grid, 30, 30, 38, 36, C['TURRET_SIL'])
    apply_outline(grid, C['OUT'])
    return grid

# 17. COMPASS NAVIGATION (prod_objects_0017)
def draw_compass_navigation() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'MAP_PARCH': hex_to_rgba("#FEF3C7"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'DIAL_WHT':  hex_to_rgba("#FFFFFF"),
        'NEEDLE_RED':hex_to_rgba("#DC2626"),
        'NEEDLE_BLU':hex_to_rgba("#2563EB"),
        'PIVOT_GLD': hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['MAP_PARCH'])
    # Brass loop top ring
    draw_ring(grid, 10, 32, 6, 2, C['BRASS_HI'])
    # Circular brass casing
    draw_circle(grid, 36, 32, 22, C['BRASS_M'])
    grid[18:24, 24:40] = C['BRASS_HI']
    grid[48:58, 24:40] = C['BRASS_DK']
    # Inner white compass rose dial
    draw_circle(grid, 36, 32, 16, C['DIAL_WHT'])
    # Cardinal points
    grid[22, 32] = C['BRASS_DK'] # N
    grid[50, 32] = C['BRASS_DK'] # S
    grid[36, 18] = C['BRASS_DK'] # W
    grid[36, 46] = C['BRASS_DK'] # E
    # Diamond magnetized needle (North red, South blue)
    draw_triangle(grid, (36, 30), (36, 34), (23, 32), C['NEEDLE_RED'])
    draw_triangle(grid, (36, 30), (36, 34), (49, 32), C['NEEDLE_BLU'])
    draw_circle(grid, 36, 32, 2, C['PIVOT_GLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 18. HOURGLASS BRASS (prod_objects_0018)
def draw_hourglass_brass() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'WALL_PALE': hex_to_rgba("#FEF3C7"),
        'OAK_DESK':  hex_to_rgba("#451A03"),
        'BRASS_DK':  hex_to_rgba("#78350F"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'GLASS_RIM': hex_to_rgba("#94A3B8"),
        'GLASS_HI':  hex_to_rgba("#E2E8F0"),
        'SAND_GOLD': hex_to_rgba("#F59E0B"),
        'SAND_LGT':  hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['WALL_PALE'])
    draw_rect(grid, 49, 0, 63, 63, C['OAK_DESK'])
    # Circular brass top & base plates
    draw_ellipse(grid, 10, 32, 3, 16, C['BRASS_M'])
    grid[9:11, 20:44] = C['BRASS_HI']
    draw_ellipse(grid, 54, 32, 3, 16, C['BRASS_M'])
    grid[53:55, 20:44] = C['BRASS_DK']
    # Brass twisted spindle pillars
    draw_line(grid, 10, 18, 54, 18, C['BRASS_HI'], 2)
    draw_line(grid, 10, 46, 54, 46, C['BRASS_DK'], 2)
    # Blown double glass bulbs
    draw_triangle(grid, (12, 20), (12, 44), (32, 32), C['GLASS_RIM'])
    draw_triangle(grid, (52, 20), (52, 44), (32, 32), C['GLASS_RIM'])
    # Falling golden grains
    draw_triangle(grid, (16, 24), (16, 40), (28, 32), C['SAND_GOLD'])
    draw_line(grid, 28, 32, 48, 32, C['SAND_LGT'], 1)
    draw_triangle(grid, (42, 28), (42, 36), (50, 32), C['SAND_GOLD'])
    draw_line(grid, 14, 22, 28, 30, C['GLASS_HI'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 19. WALL CLOCK PENDULUM (prod_objects_0019)
def draw_wall_clock_pendulum() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'WALL_PALE': hex_to_rgba("#F1F5F9"),
        'WOOD_DK':   hex_to_rgba("#451A03"),
        'WOOD_M':    hex_to_rgba("#78350F"),
        'WOOD_HI':   hex_to_rgba("#B45309"),
        'DIAL_WHT':  hex_to_rgba("#FEF3C7"),
        'HAND_BLK':  hex_to_rgba("#09090B"),
        'BRASS_BOB': hex_to_rgba("#F59E0B"),
        'BRASS_HI':  hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['WALL_PALE'])
    # Carved wooden regulator clock cabinet
    draw_rect(grid, 10, 18, 56, 46, C['WOOD_M'])
    grid[10:56, 18:22] = C['WOOD_HI']
    grid[10:56, 42:46] = C['WOOD_DK']
    # Round upper dial
    draw_circle(grid, 24, 32, 11, C['DIAL_WHT'])
    grid[18, 32] = C['HAND_BLK']
    grid[30, 32] = C['HAND_BLK']
    grid[24, 26] = C['HAND_BLK']
    grid[24, 38] = C['HAND_BLK']
    draw_line(grid, 24, 32, 20, 32, C['HAND_BLK'], 2)
    draw_line(grid, 24, 32, 24, 36, C['HAND_BLK'], 1)
    # Glass pendulum chamber below
    draw_line(grid, 36, 32, 48, 32, C['BRASS_BOB'], 2)
    draw_circle(grid, 48, 32, 5, C['BRASS_BOB'])
    grid[47, 31] = C['BRASS_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 20. ROTARY TELEPHONE (prod_objects_0020)
def draw_rotary_telephone() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'DESK_DK':   hex_to_rgba("#334155"),
        'BAKE_BLK':  hex_to_rgba("#18181B"),
        'BAKE_DK':   hex_to_rgba("#27272A"),
        'BAKE_HI':   hex_to_rgba("#52525B"),
        'CHROME_DK': hex_to_rgba("#94A3B8"),
        'CHROME_HI': hex_to_rgba("#F8FAFC"),
        'DIAL_NUM':  hex_to_rgba("#FFFFFF"),
        'CORD_DK':   hex_to_rgba("#09090B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DESK_DK'])
    # Handset resting across cradle horns
    draw_rect(grid, 14, 12, 22, 52, C['BAKE_BLK'])
    grid[14:17, 14:50] = C['BAKE_HI']
    draw_circle(grid, 18, 16, 5, C['BAKE_BLK'])
    draw_circle(grid, 18, 48, 5, C['BAKE_BLK'])
    # Trapezoidal bakelite phone body
    draw_triangle(grid, (24, 18), (24, 46), (54, 12), C['BAKE_BLK'])
    draw_triangle(grid, (24, 46), (54, 12), (54, 52), C['BAKE_BLK'])
    grid[42:54, 14:50] = C['BAKE_DK']
    # Clear rotary dial wheel
    draw_circle(grid, 38, 32, 10, C['CHROME_HI'])
    draw_circle(grid, 38, 32, 8, C['CHROME_DK'])
    # Finger holes
    for r, c in [(32, 32), (34, 37), (38, 39), (42, 37), (44, 32)]:
        grid[r, c] = C['DIAL_NUM']
    apply_outline(grid, C['OUT'])
    return grid

# 21. RETRO TELEVISION CRT (prod_objects_0021)
def draw_retro_television_crt() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'WALL_BG':   hex_to_rgba("#FEF3C7"),
        'CAB_WOOD':  hex_to_rgba("#78350F"),
        'CAB_DK':    hex_to_rgba("#451A03"),
        'SCREEN_DK': hex_to_rgba("#0F172A"),
        'SCREEN_CYN':hex_to_rgba("#0284C7"),
        'STATIC_HI': hex_to_rgba("#E0F2FE"),
        'KNOB_SILV': hex_to_rgba("#CBD5E1"),
        'ANTENNA':   hex_to_rgba("#94A3B8"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['WALL_BG'])
    # V-shaped rabbit ear telescoping antennas
    draw_line(grid, 8, 16, 20, 32, C['ANTENNA'], 2)
    draw_line(grid, 8, 48, 20, 32, C['ANTENNA'], 2)
    # Heavy wooden TV console cabinet
    draw_rect(grid, 20, 10, 54, 54, C['CAB_WOOD'])
    grid[20:54, 48:54] = C['CAB_DK']
    # Curved convex CRT glass tube screen
    draw_rect(grid, 24, 14, 50, 42, C['SCREEN_DK'])
    draw_ellipse(grid, 37, 28, 11, 12, C['SCREEN_CYN'])
    grid[35:39, 24:32] = C['STATIC_HI']
    # Channel and volume rotary knobs & speaker grill
    draw_circle(grid, 28, 46, 3, C['KNOB_SILV'])
    draw_circle(grid, 38, 46, 3, C['KNOB_SILV'])
    for r in [44, 47, 50]: draw_line(grid, r, 44, r, 48, C['SCREEN_DK'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 22. BOOMBOX CASSETTE (prod_objects_0022)
def draw_boombox_cassette() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'WALL_DK':   hex_to_rgba("#1E293B"),
        'BODY_SILV': hex_to_rgba("#94A3B8"),
        'BODY_HI':   hex_to_rgba("#E2E8F0"),
        'BODY_DK':   hex_to_rgba("#475569"),
        'SPKR_CONE': hex_to_rgba("#0F172A"),
        'SPKR_FOAM': hex_to_rgba("#38BDF8"),
        'DECK_CLR':  hex_to_rgba("#64748B"),
        'TAPE_PINK': hex_to_rgba("#EC4899"),
        'HANDLE_SIL':hex_to_rgba("#CBD5E1"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['WALL_DK'])
    # Rectangular carry handle bar on top
    draw_rect(grid, 12, 18, 18, 46, C['HANDLE_SIL'])
    grid[15:18, 22:42] = C['WALL_DK']
    # Heavy rectangular silver blaster body
    draw_rect(grid, 18, 8, 54, 56, C['BODY_SILV'])
    grid[18:22, 10:54] = C['BODY_HI']
    grid[48:54, 10:54] = C['BODY_DK']
    # Twin giant stereo speaker grilles
    draw_circle(grid, 36, 18, 9, C['SPKR_CONE'])
    draw_ring(grid, 36, 18, 7, 1, C['SPKR_FOAM'])
    draw_circle(grid, 36, 46, 9, C['SPKR_CONE'])
    draw_ring(grid, 36, 46, 7, 1, C['SPKR_FOAM'])
    # Center cassette door with view window
    draw_rect(grid, 28, 28, 44, 36, C['DECK_CLR'])
    draw_rect(grid, 32, 29, 40, 35, C['TAPE_PINK'])
    apply_outline(grid, C['OUT'])
    return grid

# 23. CASSETTE TAPE MUSIC (prod_objects_0023)
def draw_cassette_tape_music() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'DESK_PALE': hex_to_rgba("#FEF3C7"),
        'SHELL_BLK': hex_to_rgba("#18181B"),
        'SHELL_DK':  hex_to_rgba("#27272A"),
        'LABEL_YEL': hex_to_rgba("#FDE047"),
        'LABEL_ORNG':hex_to_rgba("#FB923C"),
        'WINDOW_CLR':hex_to_rgba("#E2E8F0"),
        'TAPE_BRN':  hex_to_rgba("#78350F"),
        'HUB_WHT':   hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DESK_PALE'])
    # Rectangular compact cassette plastic shell
    draw_rect(grid, 18, 8, 48, 56, C['SHELL_BLK'])
    grid[18:22, 10:54] = C['SHELL_DK']
    # Slanted adhesive paper track label
    draw_rect(grid, 22, 12, 42, 52, C['LABEL_YEL'])
    draw_rect(grid, 24, 14, 28, 50, C['LABEL_ORNG'])
    # Center clear tape counter window
    draw_rect(grid, 30, 20, 38, 44, C['WINDOW_CLR'])
    # Twin magnetic tape spools
    draw_circle(grid, 34, 24, 4, C['TAPE_BRN'])
    draw_circle(grid, 34, 40, 4, C['TAPE_BRN'])
    draw_circle(grid, 34, 24, 2, C['HUB_WHT'])
    draw_circle(grid, 34, 40, 2, C['HUB_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 24. VINYL RECORD PLAYER (prod_objects_0024)
def draw_vinyl_record_player() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'DESK_DK':   hex_to_rgba("#334155"),
        'PLINTH_WOOD':hex_to_rgba("#78350F"),
        'PLINTH_DK': hex_to_rgba("#451A03"),
        'VINYL_BLK': hex_to_rgba("#09090B"),
        'GROOVE_GRY':hex_to_rgba("#27272A"),
        'LABEL_RED': hex_to_rgba("#EF4444"),
        'LABEL_GLD': hex_to_rgba("#FACC15"),
        'ARM_SILV':  hex_to_rgba("#E2E8F0"),
        'CART_RED':  hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DESK_DK'])
    # Wooden turntable plinth deck
    draw_rect(grid, 14, 10, 52, 54, C['PLINTH_WOOD'])
    grid[46:52, 10:54] = C['PLINTH_DK']
    # 12-inch microgroove vinyl LP disc
    draw_circle(grid, 32, 28, 16, C['VINYL_BLK'])
    draw_ring(grid, 32, 28, 12, 1, C['GROOVE_GRY'])
    draw_ring(grid, 32, 28, 8, 1, C['GROOVE_GRY'])
    # Center record label
    draw_circle(grid, 32, 28, 5, C['LABEL_RED'])
    grid[32, 28] = C['LABEL_GLD']
    # Tonearm pivot base & balanced aluminum arm
    draw_circle(grid, 22, 48, 4, C['ARM_SILV'])
    draw_line(grid, 22, 48, 38, 38, C['ARM_SILV'], 2)
    # Phono cartridge stylus at record edge
    draw_rect(grid, 37, 36, 40, 40, C['CART_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 25. FILM CAMERA 35MM (prod_objects_0025)
def draw_film_camera_35mm() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'BG_PALE':   hex_to_rgba("#F1F5F9"),
        'CHROME_DK': hex_to_rgba("#94A3B8"),
        'CHROME_HI': hex_to_rgba("#F8FAFC"),
        'LEATHER_BLK':hex_to_rgba("#18181B"),
        'LENS_RIM':  hex_to_rgba("#334155"),
        'LENS_BLU':  hex_to_rgba("#0284C7"),
        'LENS_HI':   hex_to_rgba("#67E8F9"),
        'LENS_SPEC': hex_to_rgba("#FFFFFF"),
        'BUTTON_RED':hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_PALE'])
    # Silver top plate with viewfinder prism bump
    draw_rect(grid, 18, 12, 26, 52, C['CHROME_DK'])
    grid[18:22, 14:50] = C['CHROME_HI']
    draw_triangle(grid, (14, 32), (18, 26), (18, 38), C['CHROME_HI'])
    # Shutter release button
    draw_rect(grid, 15, 16, 18, 20, C['BUTTON_RED'])
    # Textured vulcanite black leatherette body wrap
    draw_rect(grid, 26, 12, 50, 52, C['LEATHER_BLK'])
    # Circular 50mm f/1.4 prime lens barrel
    draw_circle(grid, 38, 32, 14, C['LENS_RIM'])
    draw_circle(grid, 38, 32, 11, C['LENS_BLU'])
    draw_circle(grid, 38, 32, 6, C['LENS_HI'])
    grid[35:37, 29:31] = C['LENS_SPEC']
    apply_outline(grid, C['OUT'])
    return grid

# 26. MOVIE PROJECTOR REEL (prod_objects_0026)
def draw_movie_projector_reel() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'CINEMA_DK': hex_to_rgba("#0F172A"),
        'TABLE_WOOD':hex_to_rgba("#78350F"),
        'TABLE_HI':  hex_to_rgba("#B45309"),
        'CAST_M':    hex_to_rgba("#334155"),
        'CAST_DK':   hex_to_rgba("#1E293B"),
        'REEL_SILV': hex_to_rgba("#CBD5E1"),
        'REEL_HI':   hex_to_rgba("#F1F5F9"),
        'FILM_BRN':  hex_to_rgba("#451A03"),
        'BEAM_YEL':  hex_to_rgba("#FEF08A"),
        'LENS_BLU':  hex_to_rgba("#38BDF8"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['CINEMA_DK'])
    # Wooden projector cart table
    draw_rect(grid, 54, 8, 62, 56, C['TABLE_WOOD'])
    grid[54:56, 8:56] = C['TABLE_HI']
    # Beam of projection light shining right
    draw_triangle(grid, (36, 42), (24, 63), (48, 63), C['BEAM_YEL'])
    # Cast metal projector body
    draw_rect(grid, 30, 20, 54, 42, C['CAST_M'])
    grid[46:54, 20:42] = C['CAST_DK']
    # Cylindrical projection lens
    draw_rect(grid, 34, 38, 38, 44, C['LENS_BLU'])
    # Dual spoked film supply & take-up reels
    draw_ring(grid, 18, 18, 10, 2, C['REEL_SILV'])
    draw_circle(grid, 18, 18, 6, C['FILM_BRN'])
    grid[12:15, 16:20] = C['REEL_HI']
    draw_ring(grid, 18, 42, 10, 2, C['REEL_SILV'])
    draw_circle(grid, 18, 42, 6, C['FILM_BRN'])
    grid[12:15, 40:44] = C['REEL_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 27. ELECTRIC GUITAR STRAT (prod_objects_0027)
def draw_electric_guitar_strat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'STAGE_DK':  hex_to_rgba("#18181B"),
        'BODY_RED':  hex_to_rgba("#DC2626"),
        'BODY_DK':   hex_to_rgba("#991B1B"),
        'BODY_HI':   hex_to_rgba("#F87171"),
        'GUARD_WHT': hex_to_rgba("#FFFFFF"),
        'NECK_MAPLE':hex_to_rgba("#FED7AA"),
        'FRET_SILV': hex_to_rgba("#94A3B8"),
        'PICKUP_BLK':hex_to_rgba("#09090B"),
        'KNOB_CHR':  hex_to_rgba("#CBD5E1"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['STAGE_DK'])
    # Long maple neck with frets
    draw_line(grid, 6, 16, 40, 36, C['NECK_MAPLE'], 4)
    # Asymmetrical double-cutaway Stratocaster body
    draw_ellipse(grid, 44, 38, 14, 18, C['BODY_RED'])
    grid[46:56, 32:50] = C['BODY_DK']
    grid[34:40, 26:36] = C['BODY_HI']
    # White 3-ply pickguard
    draw_ellipse(grid, 42, 38, 10, 10, C['GUARD_WHT'])
    # Three single-coil pickups
    grid[38:40, 34:40] = C['PICKUP_BLK']
    grid[42:44, 36:42] = C['PICKUP_BLK']
    grid[46:48, 38:44] = C['PICKUP_BLK']
    # Volume/tone knobs
    grid[46, 46] = C['KNOB_CHR']
    grid[49, 44] = C['KNOB_CHR']
    apply_outline(grid, C['OUT'])
    return grid

# 28. ACOUSTIC GUITAR SUNBURST (prod_objects_0028)
def draw_acoustic_guitar_sunburst() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'ROOM_BG':   hex_to_rgba("#FEF3C7"),
        'BURST_DK':  hex_to_rgba("#451A03"),
        'BURST_M':   hex_to_rgba("#B45309"),
        'BURST_GLD': hex_to_rgba("#FDE047"),
        'HOLE_BLK':  hex_to_rgba("#09090B"),
        'ROSETTE':   hex_to_rgba("#FED7AA"),
        'NECK_MAHOG':hex_to_rgba("#78350F"),
        'BRIDGE_DK': hex_to_rgba("#27272A"),
        'STRING_STL':hex_to_rgba("#E2E8F0"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ROOM_BG'])
    # Mahogany neck extending to headstock
    draw_line(grid, 6, 32, 30, 32, C['NECK_MAHOG'], 4)
    # Figure-eight acoustic dreadnought body
    draw_circle(grid, 46, 32, 14, C['BURST_DK'])
    draw_circle(grid, 34, 32, 10, C['BURST_DK'])
    # Warm amber tobacco sunburst gradient
    draw_circle(grid, 44, 32, 11, C['BURST_M'])
    draw_circle(grid, 35, 32, 7, C['BURST_M'])
    draw_circle(grid, 42, 32, 6, C['BURST_GLD'])
    # Circular soundhole and rosette rings
    draw_circle(grid, 36, 32, 4, C['HOLE_BLK'])
    draw_ring(grid, 36, 32, 5, 1, C['ROSETTE'])
    # Rosewood bridge
    draw_rect(grid, 48, 28, 51, 36, C['BRIDGE_DK'])
    # Steel acoustic strings
    draw_line(grid, 8, 32, 48, 32, C['STRING_STL'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 29. GRAND PIANO KEYS (prod_objects_0029)
def draw_grand_piano_keys() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'HALL_DK':   hex_to_rgba("#1E1B4B"),
        'BODY_EBON': hex_to_rgba("#18181B"),
        'BODY_HI':   hex_to_rgba("#3F3F46"),
        'PROP_GLD':  hex_to_rgba("#F59E0B"),
        'KEY_WHT':   hex_to_rgba("#F8FAFC"),
        'KEY_SHD':   hex_to_rgba("#CBD5E1"),
        'KEY_BLK':   hex_to_rgba("#09090B"),
        'LID_INNER': hex_to_rgba("#451A03"),
        'FELT_RED':  hex_to_rgba("#DC2626"),
        'SHEET_WHT': hex_to_rgba("#FEF9C3"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['HALL_DK'])
    # Polished concert grand body curves
    draw_triangle(grid, (14, 12), (44, 10), (44, 52), C['BODY_EBON'])
    draw_ellipse(grid, 28, 34, 16, 18, C['BODY_EBON'])
    # Raised piano lid propped open with gold stick
    draw_triangle(grid, (8, 20), (38, 12), (38, 54), C['LID_INNER'])
    draw_line(grid, 18, 38, 34, 38, C['PROP_GLD'], 2)
    # Sheet music on desk stand
    draw_rect(grid, 34, 28, 42, 38, C['SHEET_WHT'])
    # Red felt keybed fallboard strip
    draw_rect(grid, 42, 12, 44, 52, C['FELT_RED'])
    # Straight keyboard keybed at front
    draw_rect(grid, 44, 12, 54, 52, C['KEY_WHT'])
    grid[52:54, 12:52] = C['KEY_SHD']
    # Ebony sharp/flat black keys
    for c in [16, 20, 26, 30, 34, 40, 44, 48]:
        draw_rect(grid, 44, c, 50, c+2, C['KEY_BLK'])
    apply_outline(grid, C['OUT'])
    return grid

# 30. SAXOPHONE BRASS (prod_objects_0030)
def draw_saxophone_brass() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'JAZZ_DK':   hex_to_rgba("#18181B"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'BRASS_SHN': hex_to_rgba("#FEF08A"),
        'MOUTH_BLK': hex_to_rgba("#09090B"),
        'KEY_PEARL': hex_to_rgba("#F8FAFC"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['JAZZ_DK'])
    # Curved swan neck & black mouthpiece
    draw_line(grid, 10, 20, 14, 26, C['MOUTH_BLK'], 3)
    draw_line(grid, 14, 26, 22, 28, C['BRASS_HI'], 4)
    # Tapered vertical brass body tube
    draw_line(grid, 22, 28, 48, 28, C['BRASS_M'], 6)
    grid[24:46, 28] = C['BRASS_HI']
    # U-tube bow curve at bottom
    draw_ellipse(grid, 50, 34, 8, 10, C['BRASS_M'])
    grid[48:54, 30:38] = C['BRASS_DK']
    # Flaring bell horn pointing upward on right
    draw_triangle(grid, (34, 42), (48, 38), (48, 46), C['BRASS_HI'])
    draw_ellipse(grid, 32, 42, 5, 8, C['BRASS_SHN'])
    # Pearl touch keys along body
    for r in [26, 32, 38, 44]: grid[r, 26] = C['KEY_PEARL']
    apply_outline(grid, C['OUT'])
    return grid

# 31. VIOLIN WITH BOW (prod_objects_0031)
def draw_violin_with_bow() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'ROOM_DK':   hex_to_rgba("#27272A"),
        'SPRUCE_GLD':hex_to_rgba("#F59E0B"),
        'SPRUCE_DK': hex_to_rgba("#B45309"),
        'MAPLE_BRN': hex_to_rgba("#78350F"),
        'EBONY_BLK': hex_to_rgba("#09090B"),
        'FHOLE_BLK': hex_to_rgba("#18181B"),
        'BOW_WOOD':  hex_to_rgba("#9A3412"),
        'HORSE_HAIR':hex_to_rgba("#F8FAFC"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ROOM_DK'])
    # Slanted wooden violin bow
    draw_line(grid, 8, 12, 54, 52, C['BOW_WOOD'], 2)
    draw_line(grid, 9, 13, 55, 53, C['HORSE_HAIR'], 1)
    # Scroll pegbox and ebony fingerboard
    draw_line(grid, 10, 32, 34, 32, C['EBONY_BLK'], 3)
    # Hourglass violin body bouts
    draw_circle(grid, 46, 32, 12, C['SPRUCE_GLD'])
    draw_circle(grid, 34, 32, 9, C['SPRUCE_GLD'])
    grid[42:54, 36:44] = C['SPRUCE_DK']
    # Distinctive carved f-holes
    grid[38:44, 28] = C['FHOLE_BLK']
    grid[38:44, 36] = C['FHOLE_BLK']
    # Maple bridge and ebony tailpiece
    draw_rect(grid, 44, 30, 46, 34, C['MAPLE_BRN'])
    draw_triangle(grid, (48, 32), (54, 30), (54, 34), C['EBONY_BLK'])
    apply_outline(grid, C['OUT'])
    return grid

# 32. DRUM KIT SNARE (prod_objects_0032)
def draw_drum_kit_snare() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'STAGE_DK':  hex_to_rgba("#18181B"),
        'STAND_CHR': hex_to_rgba("#94A3B8"),
        'STAND_HI':  hex_to_rgba("#E2E8F0"),
        'SHELL_BLU': hex_to_rgba("#2563EB"),
        'SHELL_DK':  hex_to_rgba("#1D4ED8"),
        'RIM_CHR':   hex_to_rgba("#CBD5E1"),
        'HEAD_COAT': hex_to_rgba("#F8FAFC"),
        'STICK_WOOD':hex_to_rgba("#FED7AA"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['STAGE_DK'])
    # Chrome snare stand tripod
    draw_line(grid, 44, 32, 60, 20, C['STAND_CHR'], 2)
    draw_line(grid, 44, 32, 60, 44, C['STAND_CHR'], 2)
    draw_line(grid, 44, 32, 60, 32, C['STAND_HI'], 2)
    # Cylindrical metal/wood snare drum shell
    draw_rect(grid, 28, 14, 44, 50, C['SHELL_BLU'])
    grid[28:44, 38:50] = C['SHELL_DK']
    # Triple-flanged hoop chrome rims
    draw_ellipse(grid, 28, 32, 6, 18, C['RIM_CHR'])
    draw_ellipse(grid, 44, 32, 5, 18, C['RIM_CHR'])
    # Coated white batter drumhead
    draw_ellipse(grid, 28, 32, 4, 16, C['HEAD_COAT'])
    # Pair of crossed hickory drumsticks
    draw_line(grid, 18, 16, 36, 44, C['STICK_WOOD'], 2)
    draw_line(grid, 18, 48, 36, 20, C['STICK_WOOD'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 33. KEROSENE LANTERN (prod_objects_0033)
def draw_kerosene_lantern() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'NIGHT_DK':  hex_to_rgba("#0F172A"),
        'PORCH_WOOD':hex_to_rgba("#78350F"),
        'METAL_RED': hex_to_rgba("#DC2626"),
        'METAL_DK':  hex_to_rgba("#991B1B"),
        'BAIL_WIRE': hex_to_rgba("#94A3B8"),
        'GLOBE_YEL': hex_to_rgba("#FEF08A"),
        'FLAME_ORNG':hex_to_rgba("#F97316"),
        'FLAME_CORE':hex_to_rgba("#FFFFFF"),
        'CAP_VENT':  hex_to_rgba("#B91C1C"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['NIGHT_DK'])
    draw_rect(grid, 49, 0, 63, 63, C['PORCH_WOOD'])
    # Star speck in sky
    grid[8, 12] = C['FLAME_CORE']
    grid[12, 50] = C['FLAME_CORE']
    # Looped wire bail carrying handle
    draw_ring(grid, 12, 32, 8, 2, C['BAIL_WIRE'])
    # Perforated ventilated chimney cap
    draw_rect(grid, 16, 26, 22, 38, C['CAP_VENT'])
    # Bulging clear glass globe lantern chimney
    draw_ellipse(grid, 32, 32, 10, 12, C['GLOBE_YEL'])
    # Bright burning kerosene flame inside
    draw_triangle(grid, (28, 32), (36, 29), (36, 35), C['FLAME_ORNG'])
    grid[32:35, 31:33] = C['FLAME_CORE']
    # Stamped tin fuel fount reservoir tank base
    draw_rect(grid, 42, 20, 56, 44, C['METAL_RED'])
    grid[42:56, 36:44] = C['METAL_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 34. CANDELABRA CANDLE (prod_objects_0034)
def draw_candelabra_candle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'ROOM_DK':   hex_to_rgba("#1E1B4B"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'WAX_WHT':   hex_to_rgba("#FEF3C7"),
        'WAX_SHD':   hex_to_rgba("#FED7AA"),
        'FLAME_YEL': hex_to_rgba("#FEF08A"),
        'FLAME_ORNG':hex_to_rgba("#F97316"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ROOM_DK'])
    # Heavy ornate stepped brass candelabrum base
    draw_ellipse(grid, 54, 32, 4, 16, C['BRASS_M'])
    grid[52:54, 22:42] = C['BRASS_HI']
    # Center stem and sweeping curved side arms
    draw_line(grid, 30, 32, 54, 32, C['BRASS_M'], 4)
    draw_line(grid, 36, 18, 36, 46, C['BRASS_M'], 3)
    draw_line(grid, 30, 18, 36, 18, C['BRASS_M'], 3)
    draw_line(grid, 30, 46, 36, 46, C['BRASS_M'], 3)
    # Three ivory taper candles
    for c in [18, 32, 46]:
        draw_rect(grid, 18, c-2, 30, c+2, C['WAX_WHT'])
        grid[18:30, c+1] = C['WAX_SHD']
        # Teardrop glowing candle flames
        draw_triangle(grid, (10, c), (16, c-2), (16, c+2), C['FLAME_ORNG'])
        grid[12:15, c] = C['FLAME_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 35. DESK LAMP BANKER (prod_objects_0035)
def draw_desk_lamp_banker() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'WALL_AMBER':hex_to_rgba("#FEF3C7"),
        'DESK_MAHOG':hex_to_rgba("#451A03"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'GLASS_EMER':hex_to_rgba("#047857"),
        'GLASS_HI':  hex_to_rgba("#34D399"),
        'GLOW_YEL':  hex_to_rgba("#FEF08A"),
        'PULL_CHAIN':hex_to_rgba("#FDE047"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['WALL_AMBER'])
    draw_rect(grid, 49, 0, 63, 63, C['DESK_MAHOG'])
    # Stepped circular brass pedestal base
    draw_ellipse(grid, 54, 32, 4, 16, C['BRASS_M'])
    grid[52:54, 20:44] = C['BRASS_HI']
    # Arching curved brass gooseneck arm
    draw_line(grid, 24, 32, 54, 32, C['BRASS_M'], 4)
    grid[26:50, 31] = C['BRASS_HI']
    # Iconic emerald green glass half-cylinder lampshade
    draw_rect(grid, 16, 16, 26, 48, C['GLASS_EMER'])
    grid[16:20, 18:46] = C['GLASS_HI']
    # Warm golden light glowing from underneath
    draw_triangle(grid, (26, 18), (26, 46), (42, 32), C['GLOW_YEL'])
    # Beaded brass pull chain hanging down
    draw_line(grid, 26, 38, 40, 38, C['PULL_CHAIN'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 36. LAVA LAMP RETRO (prod_objects_0036)
def draw_lava_lamp_retro() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'ROOM_DK':   hex_to_rgba("#18181B"),
        'CONE_SILV': hex_to_rgba("#CBD5E1"),
        'CONE_DK':   hex_to_rgba("#64748B"),
        'CONE_HI':   hex_to_rgba("#F8FAFC"),
        'LIQ_PURP':  hex_to_rgba("#581C87"),
        'WAX_RED':   hex_to_rgba("#EF4444"),
        'WAX_ORNG':  hex_to_rgba("#F97316"),
        'WAX_HI':    hex_to_rgba("#FDE047"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ROOM_DK'])
    # Brushed aluminum conical pointed cap
    draw_triangle(grid, (8, 32), (18, 26), (18, 38), C['CONE_SILV'])
    grid[12:18, 30:33] = C['CONE_HI']
    # Brushed aluminum conical flared pedestal base
    draw_triangle(grid, (48, 26), (48, 38), (58, 20), C['CONE_SILV'])
    draw_triangle(grid, (48, 38), (58, 20), (58, 44), C['CONE_SILV'])
    grid[48:58, 36:44] = C['CONE_DK']
    # Translucent glass tapered hourglass vessel
    draw_rect(grid, 18, 24, 48, 40, C['LIQ_PURP'])
    # Rising and sinking undulating warm paraffin wax blobs
    draw_circle(grid, 42, 32, 6, C['WAX_RED'])
    grid[41:43, 31:33] = C['WAX_ORNG']
    draw_circle(grid, 26, 32, 5, C['WAX_RED'])
    grid[25:27, 31:33] = C['WAX_HI']
    draw_circle(grid, 34, 30, 3, C['WAX_ORNG'])
    apply_outline(grid, C['OUT'])
    return grid

# 37. NEON SIGN OPEN (prod_objects_0037)
def draw_neon_sign_open() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'BRICK_DK':  hex_to_rgba("#1C1917"),
        'BRICK_M':   hex_to_rgba("#292524"),
        'TUBE_CYAN': hex_to_rgba("#06B6D4"),
        'GLOW_CYAN': hex_to_rgba("#67E8F9"),
        'CORE_WHT':  hex_to_rgba("#FFFFFF"),
        'TUBE_RED':  hex_to_rgba("#EF4444"),
        'GLOW_RED':  hex_to_rgba("#FCA5A5"),
        'FRAME_BLK': hex_to_rgba("#18181B"),
        'CHAIN_SILV':hex_to_rgba("#94A3B8"),
        'STAR_YEL':  hex_to_rgba("#FDE047"),
    }
    # Dark gritty brick alley wall
    draw_rect(grid, 0, 0, 63, 63, C['BRICK_DK'])
    for r in [12, 24, 36, 48, 60]: draw_line(grid, r, 0, r, 63, C['BRICK_M'], 1)
    # Hanging support chains
    draw_line(grid, 4, 20, 16, 24, C['CHAIN_SILV'], 1)
    draw_line(grid, 4, 44, 16, 40, C['CHAIN_SILV'], 1)
    # Oval neon sign mounting chassis frame
    draw_ellipse(grid, 34, 32, 18, 26, C['FRAME_BLK'])
    # Glowing red outer neon border ring
    draw_ring(grid, 34, 32, 16, 3, C['TUBE_RED'])
    draw_ring(grid, 34, 32, 15, 1, C['GLOW_RED'])
    # Neon yellow accent stars
    grid[22, 32] = C['STAR_YEL']
    grid[46, 32] = C['STAR_YEL']
    # Cyan glowing 'OPEN' letters in center
    draw_line(grid, 28, 22, 40, 22, C['TUBE_CYAN'], 2)
    draw_line(grid, 28, 28, 40, 28, C['TUBE_CYAN'], 2)
    draw_line(grid, 28, 34, 40, 34, C['TUBE_CYAN'], 2)
    draw_line(grid, 28, 42, 40, 42, C['TUBE_CYAN'], 2)
    grid[34, 22] = C['CORE_WHT']
    grid[34, 28] = C['CORE_WHT']
    grid[34, 34] = C['CORE_WHT']
    grid[34, 42] = C['CORE_WHT']
    grid[30:38, 20:24] = np.where(grid[30:38, 20:24] == C['FRAME_BLK'], C['GLOW_CYAN'], grid[30:38, 20:24])
    apply_outline(grid, C['OUT'])
    return grid

# 38. VINTAGE RADIO TRANSISTOR (prod_objects_0038)
def draw_vintage_radio_transistor() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'WALL_PALE': hex_to_rgba("#FEF3C7"),
        'WOOD_DK':   hex_to_rgba("#78350F"),
        'WOOD_M':    hex_to_rgba("#B45309"),
        'WOOD_HI':   hex_to_rgba("#D97706"),
        'CLOTH_GRILL':hex_to_rgba("#FEF9C3"),
        'DIAL_YEL':  hex_to_rgba("#FACC15"),
        'NEEDLE_RED':hex_to_rgba("#DC2626"),
        'KNOB_BRN':  hex_to_rgba("#451A03"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['WALL_PALE'])
    # Rounded tabletop radio cabinet
    draw_rect(grid, 18, 12, 52, 52, C['WOOD_M'])
    grid[18:22, 14:50] = C['WOOD_HI']
    grid[48:52, 14:50] = C['WOOD_DK']
    # Woven speaker grill cloth
    draw_rect(grid, 24, 16, 44, 32, C['CLOTH_GRILL'])
    # Horizontal glass radio tuning dial display
    draw_rect(grid, 24, 36, 36, 48, C['WOOD_DK'])
    grid[28:32, 38:46] = C['DIAL_YEL']
    grid[28:32, 42] = C['NEEDLE_RED']
    # Bakelite tuning and volume knobs
    draw_circle(grid, 42, 38, 3, C['KNOB_BRN'])
    draw_circle(grid, 42, 46, 3, C['KNOB_BRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 39. SAFE VAULT DIAL (prod_objects_0039)
def draw_safe_vault_dial() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'STEEL_DK':  hex_to_rgba("#1E293B"),
        'STEEL_M':   hex_to_rgba("#334155"),
        'STEEL_HI':  hex_to_rgba("#64748B"),
        'CHROME_DK': hex_to_rgba("#94A3B8"),
        'CHROME_HI': hex_to_rgba("#F1F5F9"),
        'BRASS_HANDLE':hex_to_rgba("#F59E0B"),
        'LED_GRN':   hex_to_rgba("#22C55E"),
        'BOLT_HEAD': hex_to_rgba("#475569"),
    }
    # Heavy armored steel vault door plate
    draw_rect(grid, 0, 0, 63, 63, C['STEEL_DK'])
    draw_rect(grid, 8, 8, 56, 56, C['STEEL_M'])
    grid[8:12, 8:56] = C['STEEL_HI']
    # Status indicator LED lights
    draw_circle(grid, 14, 24, 2, C['LED_GRN'])
    draw_circle(grid, 14, 40, 2, C['BRASS_HANDLE'])
    # Corner locking bolt rivets
    for r, c in [(14, 12), (14, 52), (50, 12), (50, 52)]:
        draw_circle(grid, r, c, 3, C['BOLT_HEAD'])
    # Massive chrome combination dial ring
    draw_circle(grid, 34, 32, 14, C['CHROME_DK'])
    draw_circle(grid, 34, 32, 10, C['CHROME_HI'])
    # Center knurled turning knob
    draw_circle(grid, 34, 32, 6, C['CHROME_DK'])
    # Three-spoke brass wheel handle
    draw_line(grid, 34, 16, 34, 48, C['BRASS_HANDLE'], 2)
    draw_line(grid, 18, 32, 50, 32, C['BRASS_HANDLE'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 40. PADLOCK AND KEY (prod_objects_0040)
def draw_padlock_and_key() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'WOOD_BG':   hex_to_rgba("#FEF3C7"),
        'STEEL_SHK': hex_to_rgba("#CBD5E1"),
        'STEEL_HI':  hex_to_rgba("#F8FAFC"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'HOLE_BLK':  hex_to_rgba("#09090B"),
        'KEY_GOLD':  hex_to_rgba("#F59E0B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['WOOD_BG'])
    # Hardened steel curved shackle hoop
    draw_ring(grid, 22, 28, 10, 3, C['STEEL_SHK'])
    grid[12:15, 24:32] = C['STEEL_HI']
    grid[22:32, 20:36] = np.where(grid[22:32, 20:36] == C['STEEL_SHK'], C['WOOD_BG'], grid[22:32, 20:36])
    # Solid heavy brass padlock body
    draw_rect(grid, 28, 16, 52, 40, C['BRASS_M'])
    grid[28:52, 16:22] = C['BRASS_HI']
    grid[28:52, 34:40] = C['BRASS_DK']
    # Keyhole slit
    draw_circle(grid, 38, 28, 3, C['HOLE_BLK'])
    draw_line(grid, 38, 28, 46, 28, C['HOLE_BLK'], 2)
    # Brass key beside padlock
    draw_ring(grid, 46, 50, 4, 2, C['KEY_GOLD'])
    draw_line(grid, 26, 50, 46, 50, C['KEY_GOLD'], 2)
    draw_line(grid, 26, 46, 26, 50, C['KEY_GOLD'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 41. SWISS ARMY KNIFE (prod_objects_0041)
def draw_swiss_army_knife() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'BG_PALE':   hex_to_rgba("#F1F5F9"),
        'SCALE_RED': hex_to_rgba("#DC2626"),
        'SCALE_DK':  hex_to_rgba("#991B1B"),
        'SCALE_HI':  hex_to_rgba("#F87171"),
        'CROSS_WHT': hex_to_rgba("#FFFFFF"),
        'STEEL_BLADE':hex_to_rgba("#CBD5E1"),
        'BLADE_HI':  hex_to_rgba("#F8FAFC"),
        'CORK_DK':   hex_to_rgba("#475569"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['BG_PALE'])
    # Extended stainless steel spear point blade
    draw_triangle(grid, (10, 40), (32, 28), (32, 36), C['STEEL_BLADE'])
    grid[12:30, 32:38] = C['BLADE_HI']
    # Extended corkscrew spiral
    draw_line(grid, 20, 20, 32, 26, C['CORK_DK'], 2)
    # Iconic curved red celluloid handle scales
    draw_ellipse(grid, 42, 32, 10, 22, C['SCALE_RED'])
    grid[36:40, 16:48] = C['SCALE_HI']
    grid[46:50, 16:48] = C['SCALE_DK']
    # White Swiss cross crest emblem on shield
    draw_rect(grid, 40, 24, 44, 28, C['CROSS_WHT'])
    draw_rect(grid, 38, 25, 46, 27, C['CROSS_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 42. ANTIQUE SCISSORS (prod_objects_0042)
def draw_antique_scissors() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'FABRIC_BG': hex_to_rgba("#FEF2F2"),
        'SPOOL_WOOD':hex_to_rgba("#78350F"),
        'THREAD_RED':hex_to_rgba("#EF4444"),
        'TAPE_YEL':  hex_to_rgba("#FDE047"),
        'GOLD_DK':   hex_to_rgba("#92400E"),
        'GOLD_M':    hex_to_rgba("#D97706"),
        'GOLD_HI':   hex_to_rgba("#FBBF24"),
        'STEEL_BLADE':hex_to_rgba("#CBD5E1"),
        'BLADE_HI':  hex_to_rgba("#F8FAFC"),
        'PIVOT_CHR': hex_to_rgba("#64748B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['FABRIC_BG'])
    # Spool of red thread and measuring tape on craft table
    draw_rect(grid, 10, 10, 18, 20, C['THREAD_RED'])
    draw_rect(grid, 9, 10, 10, 20, C['SPOOL_WOOD'])
    draw_rect(grid, 18, 10, 19, 20, C['SPOOL_WOOD'])
    draw_line(grid, 58, 10, 58, 54, C['TAPE_YEL'], 2)
    # Ornate gilded stork-shaped handle finger loops
    draw_ring(grid, 46, 24, 7, 2, C['GOLD_HI'])
    draw_ring(grid, 46, 40, 7, 2, C['GOLD_HI'])
    grid[48:52, 22:26] = C['GOLD_DK']
    grid[48:52, 38:42] = C['GOLD_DK']
    # Stork plumage engraved shanks
    draw_line(grid, 30, 28, 40, 26, C['GOLD_M'], 3)
    draw_line(grid, 30, 36, 40, 38, C['GOLD_M'], 3)
    # Central screw pivot
    draw_circle(grid, 30, 32, 3, C['PIVOT_CHR'])
    # Slender tapering sharp steel beak blades
    draw_line(grid, 10, 30, 30, 32, C['STEEL_BLADE'], 3)
    draw_line(grid, 10, 34, 30, 32, C['STEEL_BLADE'], 3)
    grid[12:28, 31] = C['BLADE_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 43. FOUNTAIN PEN INK (prod_objects_0043)
def draw_fountain_pen_ink() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'PAPER_BG':  hex_to_rgba("#FFFBEB"),
        'RESIN_BLK': hex_to_rgba("#18181B"),
        'RESIN_HI':  hex_to_rgba("#3F3F46"),
        'GOLD_CLIP': hex_to_rgba("#F59E0B"),
        'GOLD_NIB':  hex_to_rgba("#FBBF24"),
        'GOLD_HI':   hex_to_rgba("#FEF08A"),
        'BREATHER':  hex_to_rgba("#09090B"),
        'INK_BOTTLE':hex_to_rgba("#1E3A8A"),
        'INK_CYAN':  hex_to_rgba("#38BDF8"),
        'BLOT_DK':   hex_to_rgba("#0C4A6E"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['PAPER_BG'])
    # Hexagonal glass ink bottle in bottom corner
    draw_rect(grid, 42, 10, 56, 26, C['INK_BOTTLE'])
    grid[44:54, 12:24] = C['INK_CYAN']
    draw_rect(grid, 38, 14, 42, 22, C['RESIN_BLK']) # Cap
    # Spilled ink blot on paper
    draw_circle(grid, 50, 34, 4, C['BLOT_DK'])
    grid[49:51, 33:35] = C['INK_CYAN']
    # Diagonal cigar-shaped resin fountain pen
    draw_line(grid, 10, 54, 42, 22, C['RESIN_BLK'], 6)
    grid[12:40, 24:52] = np.where(grid[12:40, 24:52] == C['RESIN_BLK'], C['RESIN_HI'], grid[12:40, 24:52])
    # Gold clip on cap
    draw_line(grid, 12, 52, 24, 40, C['GOLD_CLIP'], 2)
    # 14k gold bi-color fountain nib pointing toward ink
    draw_triangle(grid, (38, 26), (46, 18), (42, 22), C['GOLD_NIB'])
    grid[42, 22] = C['GOLD_HI']
    grid[40, 24] = C['BREATHER']
    apply_outline(grid, C['OUT'])
    return grid

# 44. QUILL AND INKWELL (prod_objects_0044)
def draw_quill_and_inkwell() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'DESK_DK':   hex_to_rgba("#334155"),
        'FEATHER_WHT':hex_to_rgba("#F8FAFC"),
        'FEATHER_SHD':hex_to_rgba("#CBD5E1"),
        'SHAFT_CREAM':hex_to_rgba("#FEF3C7"),
        'WELL_PEWT': hex_to_rgba("#64748B"),
        'WELL_DK':   hex_to_rgba("#1E293B"),
        'INK_BLK':   hex_to_rgba("#09090B"),
        'BRASS_RIM': hex_to_rgba("#F59E0B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DESK_DK'])
    # Pewter circular ink pot well with brass rim
    draw_ellipse(grid, 48, 22, 8, 14, C['WELL_PEWT'])
    grid[48:54, 12:32] = C['WELL_DK']
    draw_ellipse(grid, 44, 22, 3, 8, C['BRASS_RIM'])
    grid[44, 20:25] = C['INK_BLK']
    # Long graceful swan feather quill pen resting in well
    draw_line(grid, 10, 52, 44, 22, C['SHAFT_CREAM'], 2)
    draw_ellipse(grid, 22, 42, 14, 6, C['FEATHER_WHT'])
    grid[22:36, 38:46] = C['FEATHER_SHD']
    apply_outline(grid, C['OUT'])
    return grid

# 45. MAGNIFYING GLASS MAP (prod_objects_0045)
def draw_magnifying_glass_map() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'MAP_PARCH': hex_to_rgba("#FEF3C7"),
        'MAP_CONTOUR':hex_to_rgba("#D97706"),
        'SEA_CYAN':  hex_to_rgba("#BAE6FD"),
        'X_RED':     hex_to_rgba("#DC2626"),
        'ISLAND_GRN':hex_to_rgba("#16A34A"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'HANDLE_WOOD':hex_to_rgba("#78350F"),
        'LENS_CYAN': hex_to_rgba("#E0F2FE"),
        'SPEC_WHT':  hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['MAP_PARCH'])
    # Old world nautical map lines & island contour
    draw_line(grid, 8, 0, 8, 63, C['SEA_CYAN'], 2)
    draw_line(grid, 58, 0, 58, 63, C['SEA_CYAN'], 2)
    draw_ellipse(grid, 48, 48, 8, 12, C['MAP_CONTOUR'])
    # Turned rosewood handle pointing bottom-left with brass ferrule
    draw_line(grid, 40, 22, 60, 4, C['HANDLE_WOOD'], 4)
    draw_circle(grid, 40, 22, 3, C['BRASS_DK'])
    # Heavy circular brass lens bezel frame
    draw_ring(grid, 24, 38, 18, 3, C['BRASS_HI'])
    grid[22:30, 22:28] = C['BRASS_M']
    # Magnifying glass convex optics
    draw_circle(grid, 24, 38, 15, C['LENS_CYAN'])
    # Magnified green island and red treasure X visible inside lens
    draw_ellipse(grid, 24, 38, 6, 8, C['ISLAND_GRN'])
    draw_line(grid, 20, 34, 28, 42, C['X_RED'], 2)
    draw_line(grid, 20, 42, 28, 34, C['X_RED'], 2)
    # Specular curved highlight glare
    draw_line(grid, 14, 32, 20, 26, C['SPEC_WHT'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 46. ANTIQUE GLOBE STAND (prod_objects_0046)
def draw_antique_globe_stand() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'STUDY_DK':  hex_to_rgba("#1E293B"),
        'WOOD_DK':   hex_to_rgba("#451A03"),
        'WOOD_M':    hex_to_rgba("#78350F"),
        'WOOD_HI':   hex_to_rgba("#B45309"),
        'BRASS_ARM': hex_to_rgba("#F59E0B"),
        'BRASS_HI':  hex_to_rgba("#FEF08A"),
        'OCEAN_BLU': hex_to_rgba("#0284C7"),
        'LAND_GRN':  hex_to_rgba("#16A34A"),
        'LAND_GOLD': hex_to_rgba("#FDE047"),
        'EQUATOR':   hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['STUDY_DK'])
    # Carved mahogany wooden floor tripod pedestal
    draw_ellipse(grid, 54, 32, 4, 14, C['WOOD_M'])
    grid[52:54, 20:44] = C['WOOD_HI']
    draw_line(grid, 44, 32, 54, 32, C['WOOD_DK'], 4)
    # Semicircular brass meridian arm ring
    draw_ring(grid, 26, 32, 16, 2, C['BRASS_ARM'])
    grid[10, 32] = C['BRASS_HI']
    # Spherical rotating terrestrial globe
    draw_circle(grid, 26, 32, 13, C['OCEAN_BLU'])
    # Red equator line
    draw_line(grid, 26, 19, 26, 45, C['EQUATOR'], 1)
    # Continents and coastlines
    draw_ellipse(grid, 24, 28, 5, 4, C['LAND_GRN'])
    draw_ellipse(grid, 28, 36, 6, 4, C['LAND_GOLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 47. ANCHOR SHIP IRON (prod_objects_0047)
def draw_anchor_ship_iron() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'DOCK_WOOD': hex_to_rgba("#334155"),
        'ROPE_TAN':  hex_to_rgba("#D97706"),
        'ROPE_HI':   hex_to_rgba("#FDE68A"),
        'IRON_DK':   hex_to_rgba("#1E293B"),
        'IRON_M':    hex_to_rgba("#475569"),
        'IRON_HI':   hex_to_rgba("#94A3B8"),
        'RUST_ORNG': hex_to_rgba("#B45309"),
        'WEED_GRN':  hex_to_rgba("#15803D"),
        'WEED_LGT':  hex_to_rgba("#4ADE80"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DOCK_WOOD'])
    # Heavy hemp mooring rope coiled around shank
    draw_ring(grid, 12, 32, 6, 2, C['IRON_HI'])
    draw_line(grid, 14, 32, 44, 32, C['ROPE_TAN'], 4)
    grid[18:40, 31] = C['ROPE_HI']
    # Cast iron anchor shank
    draw_line(grid, 16, 32, 50, 32, C['IRON_M'], 4)
    # Horizontal wooden/iron stock bar
    draw_line(grid, 20, 16, 20, 48, C['IRON_DK'], 3)
    grid[19:22, 14:18] = C['RUST_ORNG']
    grid[19:22, 46:50] = C['RUST_ORNG']
    # Curved bottom flukes crown & pointed bill palms
    draw_ring(grid, 42, 32, 16, 4, C['IRON_M'])
    grid[26:42, 16:48] = np.where(grid[26:42, 16:48] == C['IRON_M'], C['DOCK_WOOD'], grid[26:42, 16:48])
    draw_triangle(grid, (42, 12), (48, 16), (42, 18), C['IRON_HI'])
    draw_triangle(grid, (42, 52), (48, 48), (42, 46), C['IRON_HI'])
    # Seaweed clinging to fluke
    grid[44:48, 14:18] = C['WEED_GRN']
    grid[45, 16] = C['WEED_LGT']
    apply_outline(grid, C['OUT'])
    return grid

# 48. SHIP IN BOTTLE (prod_objects_0048)
def draw_ship_in_bottle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A30"),
        'SHELF_DK':  hex_to_rgba("#1E293B"),
        'CORK_BRN':  hex_to_rgba("#78350F"),
        'GLASS_RIM': hex_to_rgba("#38BDF8"),
        'GLASS_HI':  hex_to_rgba("#E0F2FE"),
        'SEA_BLU':   hex_to_rgba("#0284C7"),
        'HULL_BRN':  hex_to_rgba("#92400E"),
        'SAIL_WHT':  hex_to_rgba("#FFFFFF"),
        'FLAG_RED':  hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SHELF_DK'])
    # Horizontal glass bottle resting on stand
    draw_rect(grid, 24, 10, 32, 18, C['GLASS_RIM']) # Bottle neck
    draw_rect(grid, 25, 10, 31, 14, C['CORK_BRN']) # Cork
    # Clear glass cylindrical flask
    draw_rect(grid, 20, 18, 44, 56, C['GLASS_RIM'])
    # Putty modeled ocean waves in bottle
    draw_rect(grid, 36, 20, 42, 54, C['SEA_BLU'])
    # Miniature 3-masted sailing clipper ship
    draw_rect(grid, 34, 26, 37, 48, C['HULL_BRN'])
    # 3 tall masts with square-rigged billowing white sails
    for c in [30, 37, 44]:
        draw_line(grid, 24, c, 34, c, C['HULL_BRN'], 1)
        draw_rect(grid, 25, c-3, 31, c+3, C['SAIL_WHT'])
    grid[23, 45] = C['FLAG_RED']
    # Horizontal glass reflection sheen
    draw_line(grid, 22, 20, 22, 54, C['GLASS_HI'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 49. WEATHER VANE ROOSTER (prod_objects_0049)
def draw_weather_vane_rooster() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'ROOF_SLATE':hex_to_rgba("#475569"),
        'IRON_DK':   hex_to_rgba("#18181B"),
        'BRASS_DK':  hex_to_rgba("#92400E"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_HI':  hex_to_rgba("#FBBF24"),
        'COMB_RED':  hex_to_rgba("#DC2626"),
        'CARDINAL':  hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    # Barn roof cupola
    draw_triangle(grid, (52, 16), (52, 48), (44, 32), C['ROOF_SLATE'])
    # Vertical iron spindle shaft
    draw_line(grid, 18, 32, 52, 32, C['IRON_DK'], 2)
    # Cardinal direction arms with letters N-S-E-W
    draw_line(grid, 38, 18, 38, 46, C['BRASS_M'], 2)
    grid[37, 18] = C['CARDINAL']
    grid[37, 46] = C['CARDINAL']
    # Proud silhouette cockerel rooster arrow
    draw_circle(grid, 22, 32, 6, C['BRASS_HI'])
    # Curving tail feathers on left
    draw_ellipse(grid, 20, 22, 8, 4, C['BRASS_M'])
    # Proud chest and beak on right
    draw_triangle(grid, (18, 36), (22, 36), (20, 42), C['BRASS_HI'])
    # Crimson comb & wattle
    grid[14:17, 32:35] = C['COMB_RED']
    grid[22, 36] = C['COMB_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 50. SNOWGLOBE WINTER (prod_objects_0050)
def draw_snowglobe_winter() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A30"),
        'WALL_WARM': hex_to_rgba("#7C2D12"),
        'MANTEL_WHT':hex_to_rgba("#E2E8F0"),
        'BASE_WOOD': hex_to_rgba("#78350F"),
        'BASE_DK':   hex_to_rgba("#451A03"),
        'BASE_GLD':  hex_to_rgba("#F59E0B"),
        'DOME_SKY':  hex_to_rgba("#0C4A6E"),
        'SNOW_WHT':  hex_to_rgba("#FFFFFF"),
        'TREE_GRN':  hex_to_rgba("#15803D"),
        'CABIN_BRN': hex_to_rgba("#9A3412"),
        'GLASS_HI':  hex_to_rgba("#E0F2FE"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['WALL_WARM'])
    draw_rect(grid, 47, 0, 63, 63, C['MANTEL_WHT'])
    # Turned walnut wooden base pedestal
    draw_ellipse(grid, 52, 32, 6, 20, C['BASE_WOOD'])
    grid[52:56, 18:46] = C['BASE_DK']
    draw_rect(grid, 46, 20, 50, 44, C['BASE_GLD'])
    # Spherical clear glass water dome
    draw_circle(grid, 26, 32, 18, C['DOME_SKY'])
    # Snow drift mound inside
    draw_ellipse(grid, 38, 32, 6, 15, C['SNOW_WHT'])
    # Tiny log cabin with snow-covered roof
    draw_rect(grid, 30, 24, 38, 34, C['CABIN_BRN'])
    draw_triangle(grid, (24, 29), (30, 22), (30, 36), C['SNOW_WHT'])
    # Little pine fir tree
    draw_triangle(grid, (26, 40), (36, 36), (36, 44), C['TREE_GRN'])
    # Floating swirling white snowflakes
    for r, c in [(14, 26), (16, 38), (20, 22), (22, 34), (24, 42), (28, 20)]:
        grid[r, c] = C['SNOW_WHT']
    # Glass spherical reflection arc
    draw_line(grid, 12, 26, 20, 18, C['GLASS_HI'], 2)
    apply_outline(grid, C['OUT'])
    return grid

OBJECTS_B2_ARTWORKS = [
    ("prod_objects_0011", "Gramophone Horn",         "objects", draw_gramophone_horn),
    ("prod_objects_0012", "Vintage Sewing Machine",   "objects", draw_vintage_sewing_machine),
    ("prod_objects_0013", "Typewriter Antique",       "objects", draw_typewriter_antique),
    ("prod_objects_0014", "Pocket Watch Gold",        "objects", draw_pocket_watch_gold),
    ("prod_objects_0015", "Telescope Brass",          "objects", draw_telescope_brass),
    ("prod_objects_0016", "Microscope Lab",           "objects", draw_microscope_lab),
    ("prod_objects_0017", "Compass Navigation",       "objects", draw_compass_navigation),
    ("prod_objects_0018", "Hourglass Brass",          "objects", draw_hourglass_brass),
    ("prod_objects_0019", "Wall Clock Pendulum",      "objects", draw_wall_clock_pendulum),
    ("prod_objects_0020", "Rotary Telephone",         "objects", draw_rotary_telephone),
    ("prod_objects_0021", "Retro Television CRT",     "objects", draw_retro_television_crt),
    ("prod_objects_0022", "Boombox Cassette",         "objects", draw_boombox_cassette),
    ("prod_objects_0023", "Cassette Tape Music",      "objects", draw_cassette_tape_music),
    ("prod_objects_0024", "Vinyl Record Player",      "objects", draw_vinyl_record_player),
    ("prod_objects_0025", "Film Camera 35mm",         "objects", draw_film_camera_35mm),
    ("prod_objects_0026", "Movie Projector Reel",     "objects", draw_movie_projector_reel),
    ("prod_objects_0027", "Electric Guitar Strat",    "objects", draw_electric_guitar_strat),
    ("prod_objects_0028", "Acoustic Guitar Sunburst", "objects", draw_acoustic_guitar_sunburst),
    ("prod_objects_0029", "Grand Piano Keys",         "objects", draw_grand_piano_keys),
    ("prod_objects_0030", "Saxophone Brass",          "objects", draw_saxophone_brass),
    ("prod_objects_0031", "Violin with Bow",          "objects", draw_violin_with_bow),
    ("prod_objects_0032", "Drum Kit Snare",           "objects", draw_drum_kit_snare),
    ("prod_objects_0033", "Kerosene Lantern",         "objects", draw_kerosene_lantern),
    ("prod_objects_0034", "Candelabra Candle",        "objects", draw_candelabra_candle),
    ("prod_objects_0035", "Desk Lamp Banker",         "objects", draw_desk_lamp_banker),
    ("prod_objects_0036", "Lava Lamp Retro",          "objects", draw_lava_lamp_retro),
    ("prod_objects_0037", "Neon Sign Open",           "objects", draw_neon_sign_open),
    ("prod_objects_0038", "Vintage Radio Transistor", "objects", draw_vintage_radio_transistor),
    ("prod_objects_0039", "Safe Vault Dial",          "objects", draw_safe_vault_dial),
    ("prod_objects_0040", "Padlock and Key",          "objects", draw_padlock_and_key),
    ("prod_objects_0041", "Swiss Army Knife",         "objects", draw_swiss_army_knife),
    ("prod_objects_0042", "Antique Scissors",         "objects", draw_antique_scissors),
    ("prod_objects_0043", "Fountain Pen Ink",         "objects", draw_fountain_pen_ink),
    ("prod_objects_0044", "Quill and Inkwell",        "objects", draw_quill_and_inkwell),
    ("prod_objects_0045", "Magnifying Glass Map",     "objects", draw_magnifying_glass_map),
    ("prod_objects_0046", "Antique Globe Stand",      "objects", draw_antique_globe_stand),
    ("prod_objects_0047", "Anchor Ship Iron",         "objects", draw_anchor_ship_iron),
    ("prod_objects_0048", "Ship in Bottle",           "objects", draw_ship_in_bottle),
    ("prod_objects_0049", "Weather Vane Rooster",     "objects", draw_weather_vane_rooster),
    ("prod_objects_0050", "Snowglobe Winter",         "objects", draw_snowglobe_winter),
]
