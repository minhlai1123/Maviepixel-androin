"""
Objects category artwork generators (prod_objects_0001 to prod_objects_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. RETRO CASSETTE (prod_objects_0001)
def draw_retro_cassette() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#09090B"),
        'CASE_BLK': hex_to_rgba("#18181B"),
        'CASE_LGT': hex_to_rgba("#3F3F46"),
        'LABEL_MAG':hex_to_rgba("#EC4899"),
        'LABEL_CYN':hex_to_rgba("#06B6D4"),
        'LABEL_YEL':hex_to_rgba("#FACC15"),
        'LABEL_W':  hex_to_rgba("#FFFFFF"),
        'WIN_CLR':  hex_to_rgba("#27272A"),
        'TAPE_BRN': hex_to_rgba("#78350F"),
        'SPOOL_W':  hex_to_rgba("#F4F4F5"),
        'SPOOL_D':  hex_to_rgba("#A1A1AA"),
        'SCREW':    hex_to_rgba("#71717A")
    }
    # Cassette Tape Body (r=16..48, c=8..56)
    draw_rect(grid, 16, 8, 48, 56, C['CASE_BLK'])
    grid[17, 9:56] = C['CASE_LGT']
    grid[16:49, 9] = C['CASE_LGT']

    # Screws in 4 corners
    for r, c in [(18, 10), (18, 54), (46, 10), (46, 54)]:
        grid[r, c] = C['SCREW']

    # Trapeze notch at bottom (r=42..48, c=16..48)
    draw_rect(grid, 42, 16, 48, 48, C['CASE_LGT'])
    draw_rect(grid, 44, 20, 48, 44, C['CASE_BLK'])

    # Synthwave Colored Label in center (r=20..40, c=12..52)
    draw_rect(grid, 20, 12, 40, 52, C['LABEL_W'])
    # Diagonal neon stripes on label
    draw_rect(grid, 20, 12, 24, 52, C['LABEL_MAG'])
    draw_rect(grid, 24, 12, 27, 52, C['LABEL_YEL'])
    draw_rect(grid, 27, 12, 30, 52, C['LABEL_CYN'])

    # Clear Tape Window in middle of label (r=28..38, c=20..44)
    draw_rect(grid, 28, 20, 38, 44, C['WIN_CLR'])
    draw_rect(grid, 30, 24, 36, 40, C['TAPE_BRN'])

    # Twin White Gear Spools (centers c=24 and c=40, r=33)
    for sc in [24, 40]:
        draw_ellipse(grid, 33, sc, 4, 4, C['SPOOL_W'])
        draw_ellipse(grid, 33, sc, 2, 2, C['SPOOL_D'])
        grid[33, sc] = C['WIN_CLR']

    apply_outline(grid, C['OUT'])
    return grid

# 2. VINTAGE CAMERA (prod_objects_0002)
def draw_vintage_camera() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#111827"),
        'CHROME_L': hex_to_rgba("#FFFFFF"),
        'CHROME_M': hex_to_rgba("#E2E8F0"),
        'CHROME_D': hex_to_rgba("#94A3B8"),
        'BODY_BLK': hex_to_rgba("#1E293B"),
        'LEATHER':  hex_to_rgba("#334155"),
        'LENS_CY':  hex_to_rgba("#38BDF8"),
        'LENS_BL':  hex_to_rgba("#0284C7"),
        'LENS_DK':  hex_to_rgba("#0F172A"),
        'LENS_AP':  hex_to_rgba("#075985"),
        'RED_DOT':  hex_to_rgba("#EF4444"),
        'FLASH_Y':  hex_to_rgba("#FEF08A"),
        'SHINE':    hex_to_rgba("#F0FDF4")
    }
    # Camera Body (r=20..50, c=10..54)
    # Leatherette textured main body (r=28..50)
    draw_rect(grid, 28, 10, 50, 54, C['BODY_BLK'])
    for r in range(29, 50):
        for c in range(11, 54):
            if (r + c) % 2 == 0: grid[r, c] = C['LEATHER']

    # Top Chrome Deck Plate (r=20..28, c=10..54)
    draw_rect(grid, 20, 10, 28, 54, C['CHROME_M'])
    grid[20, 10:55] = C['CHROME_L']
    grid[27, 10:55] = C['CHROME_D']

    # Shutter Button & Dial on top deck (c=16..20, r=16..20)
    draw_rect(grid, 17, 16, 20, 20, C['CHROME_M'])
    grid[17, 16:21] = C['CHROME_L']
    draw_rect(grid, 18, 44, 20, 48, C['CHROME_D'])

    # Viewfinder & Rangefinder windows on top deck
    draw_rect(grid, 22, 14, 26, 18, C['LENS_CY'])
    draw_rect(grid, 23, 42, 25, 45, C['FLASH_Y'])

    # Iconic Red Logo Dot on front
    draw_ellipse(grid, 31, 16, 2, 2, C['RED_DOT'])

    # Large Concentric Rangefinder Lens (centered r=38, c=34, radius 13)
    cr, cc = 38, 34
    draw_ellipse(grid, cr, cc, 13, 13, C['CHROME_D'])
    draw_ellipse(grid, cr, cc, 11, 11, C['LENS_DK'])
    draw_ellipse(grid, cr, cc, 9, 9, C['LENS_BL'])
    draw_ellipse(grid, cr, cc, 7, 7, C['LENS_AP'])
    draw_ellipse(grid, cr, cc, 4, 4, C['LENS_CY'])
    # Specular lens reflections
    draw_ellipse(grid, cr - 3, cc - 3, 2, 2, C['CHROME_L'])
    draw_ellipse(grid, cr + 4, cc + 4, 1, 1, C['LENS_CY'])

    apply_outline(grid, C['OUT'])
    return grid

# 3. TERRARIUM (prod_objects_0003)
def draw_terrarium() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#111827"),
        'CHAIN':   hex_to_rgba("#D97706"),
        'BRASS_L': hex_to_rgba("#FDE047"),
        'BRASS_M': hex_to_rgba("#CA8A04"),
        'GLASS_W': hex_to_rgba("#F8FAFC"),
        'GLASS_CY':hex_to_rgba("#E0F2FE"),
        'SUCC_L':  hex_to_rgba("#86EFAC"),
        'SUCC_M':  hex_to_rgba("#22C55E"),
        'SUCC_D':  hex_to_rgba("#15803D"),
        'IVY_L':   hex_to_rgba("#4ADE80"),
        'IVY_D':   hex_to_rgba("#166534"),
        'SOIL_D':  hex_to_rgba("#451A03"),
        'PEBBLE':  hex_to_rgba("#CBD5E1")
    }
    # Hanging Brass Chain from ceiling (r=2..16, c=32)
    for r in range(2, 16):
        grid[r, 32] = C['CHAIN'] if r % 2 == 0 else C['BRASS_L']

    # Diamond / Octahedral Faceted Glass Body:
    # Top apex at (16, 32), Widest equator at (34, 18..46), Bottom apex at (52, 32)
    for r in range(16, 35):
        t = (r - 16) / 18.0
        hw = int(t * 14)
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['GLASS_CY'])
    for r in range(35, 53):
        t = (52 - r) / 18.0
        hw = int(t * 14)
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['GLASS_CY'])

    # Soil & Sand Layer in bottom cone (r=42..51)
    for r in range(42, 52):
        t = (52 - r) / 18.0
        hw = int(t * 13)
        for c in range(32 - hw, 32 + hw + 1):
            grid[r, c] = C['PEBBLE'] if (r + c) % 3 == 0 else C['SOIL_D']

    # Central succulent rosette (r=30..42, c=24..40)
    draw_ellipse(grid, 36, 32, 6, 8, C['SUCC_M'])
    draw_ellipse(grid, 36, 32, 3, 5, C['SUCC_L'])
    grid[36, 32] = C['SUCC_D']

    # Trailing Ivy cascading out from left facet down to r=58 (r=32..58, c=10..22)
    for r in range(32, 58):
        c_vine = int(22 - (r - 32) * 0.4 + np.sin(r * 0.5) * 3)
        grid[r, c_vine] = C['IVY_D']
        if r % 3 == 0:
            grid[r, c_vine - 1] = C['IVY_L']
            grid[r, c_vine + 1] = C['IVY_L']

    # Brass Framing Struts along geometric facets
    for r in range(16, 35):
        t = (r - 16) / 18.0
        hw = int(t * 14)
        grid[r, 32 - hw] = C['BRASS_M']
        grid[r, 32 + hw] = C['BRASS_M']
    for r in range(35, 53):
        t = (52 - r) / 18.0
        hw = int(t * 14)
        grid[r, 32 - hw] = C['BRASS_M']
        grid[r, 32 + hw] = C['BRASS_M']
    # Horizontal waist strut
    draw_rect(grid, 34, 18, 35, 46, C['BRASS_M'])
    grid[34, 18:47] = C['BRASS_L']
    # Vertical front ridge strut (from 16 to 52 at c=32)
    grid[16:53, 32] = C['BRASS_M']

    # Specular Glass Highlights on right facet
    for r in range(20, 30):
        grid[r, 36 + (r - 20) // 3] = C['GLASS_W']

    apply_outline(grid, C['OUT'])
    return grid

# 4. POCKET WATCH (prod_objects_0004)
def draw_pocket_watch() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#1F1300"),
        'GOLD_L':  hex_to_rgba("#FEF08A"),
        'GOLD_M':  hex_to_rgba("#FACC15"),
        'GOLD_D':  hex_to_rgba("#CA8A04"),
        'GOLD_DK': hex_to_rgba("#854D0E"),
        'DIAL_W':  hex_to_rgba("#FFFFFF"),
        'DIAL_S':  hex_to_rgba("#E2E8F0"),
        'HAND_BLK':hex_to_rgba("#0F172A"),
        'ROMAN':   hex_to_rgba("#334155"),
        'CHAIN_L': hex_to_rgba("#FDE047"),
        'CHAIN_D': hex_to_rgba("#A16207")
    }
    # Watch Chain loop from top crown (r=4..16, c=16..32)
    for deg in range(0, 180, 15):
        rad = np.radians(deg)
        cr_c = int(12 - np.sin(rad) * 6)
        cc_c = int(24 + np.cos(rad) * 8)
        draw_ellipse(grid, cr_c, cc_c, 1, 1, C['CHAIN_L'])

    # Top Crown Stem & Bow Ring (r=12..20, c=28..36)
    draw_rect(grid, 15, 30, 20, 34, C['GOLD_M'])
    draw_ellipse(grid, 14, 32, 4, 5, C['GOLD_M'])
    draw_ellipse(grid, 14, 32, 2, 3, C['GOLD_DK'])

    # Circular Gold Pocket Watch Case (centered r=38, c=32, radius 19)
    cr, cc = 38, 32
    draw_ellipse(grid, cr, cc, 19, 19, C['GOLD_D'])
    draw_ellipse(grid, cr, cc, 17, 17, C['GOLD_M'])
    draw_ellipse(grid, cr - 1, cc - 1, 15, 15, C['GOLD_L'])

    # White Enamel Dial face (radius 13)
    draw_ellipse(grid, cr, cc, 13, 13, C['DIAL_W'])
    grid[cr+10:cr+14, cc-8:cc+9] = C['DIAL_S']

    # Roman numeral hour ticks at 12, 3, 6, 9
    grid[cr - 11, cc] = C['ROMAN'] # XII
    grid[cr + 11, cc] = C['ROMAN'] # VI
    grid[cr, cc + 11] = C['ROMAN'] # III
    grid[cr, cc - 11] = C['ROMAN'] # IX

    # Antique Filigree Hands (pointing to 10:10)
    # Hour hand (to 10 o'clock: dr=-6, dc=-4)
    for s in range(7):
        grid[cr - s, cc - int(s * 0.7)] = C['HAND_BLK']
    # Minute hand (to 2 o'clock: dr=-9, dc=5)
    for s in range(10):
        grid[cr - s, cc + int(s * 0.55)] = C['HAND_BLK']
    # Center pin
    draw_ellipse(grid, cr, cc, 2, 2, C['GOLD_M'])

    apply_outline(grid, C['OUT'])
    return grid

# 5. HOURGLASS (prod_objects_0005)
def draw_hourglass() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#1C0D02"),
        'WOOD_L':  hex_to_rgba("#B45309"),
        'WOOD_M':  hex_to_rgba("#78350F"),
        'WOOD_D':  hex_to_rgba("#451A03"),
        'GLASS_W': hex_to_rgba("#FFFFFF"),
        'GLASS_CY':hex_to_rgba("#E0F2FE"),
        'SAND_BRT':hex_to_rgba("#FBBF24"),
        'SAND_M':  hex_to_rgba("#F59E0B"),
        'SAND_D':  hex_to_rgba("#B45309"),
        'INK_BTL': hex_to_rgba("#1E293B"),
        'INK_TOP': hex_to_rgba("#94A3B8"),
        'FEATHER': hex_to_rgba("#F8FAFC"),
        'FEATH_D': hex_to_rgba("#64748B"),
        'PARCH_L': hex_to_rgba("#FEF3C7"),
        'PARCH_D': hex_to_rgba("#D97706")
    }
    # Heavy Wooden Desk Base at bottom (r=54..60, c=4..60)
    draw_rect(grid, 54, 4, 60, 60, C['WOOD_M'])
    grid[54, 4:61] = C['WOOD_L']
    grid[59:61, 4:61] = C['WOOD_D']

    # Rolled Parchment Scroll on left desk (r=50..56, c=6..18)
    draw_ellipse(grid, 52, 12, 3, 6, C['PARCH_L'])
    draw_ellipse(grid, 52, 6, 3, 2, C['PARCH_D'])

    # Glass Inkwell on right desk (r=48..56, c=46..56)
    draw_rect(grid, 48, 46, 55, 56, C['INK_BTL'])
    draw_rect(grid, 46, 49, 48, 53, C['INK_TOP'])

    # Feather Quill dipped in inkwell angled to top-right (r=16..46, c=50..58)
    for i in range(28):
        rr = 46 - i
        cc = 51 + int(i * 0.25)
        grid[rr, cc] = C['FEATHER']
        if i > 8:
            grid[rr, cc + 1] = C['FEATHER']
            grid[rr, cc - 1] = C['FEATH_D']

    # Hourglass body slightly shifted to left-center (center col = 28)
    hc = 28
    # Top and bottom brass caps
    draw_ellipse(grid, 12, hc, 3, 13, C['WOOD_M'])
    grid[11, hc-11:hc+12] = C['WOOD_L']
    draw_ellipse(grid, 48, hc, 3, 13, C['WOOD_M'])
    grid[47, hc-11:hc+12] = C['WOOD_L']

    # Supporting brass pillars at hc-12 and hc+12
    draw_rect(grid, 13, hc - 13, 47, hc - 11, C['WOOD_D'])
    grid[13:48, hc - 12] = C['WOOD_L']
    draw_rect(grid, 13, hc + 11, 47, hc + 13, C['WOOD_D'])
    grid[13:48, hc + 12] = C['WOOD_L']

    # Upper glass cone (r=15..30)
    for r in range(15, 31):
        t = (r - 15) / 15.0
        hw = int(9 - t * 7.5)
        draw_rect(grid, r, hc - hw, r, hc + hw, C['GLASS_CY'])

    # Lower glass cone (r=30..46)
    for r in range(30, 47):
        t = (r - 30) / 16.0
        hw = int(1.5 + t * 7.5)
        draw_rect(grid, r, hc - hw, r, hc + hw, C['GLASS_CY'])

    # Golden Sand in top bulb
    for r in range(21, 31):
        t = (r - 15) / 15.0
        hw = int(8 - t * 6.5)
        draw_rect(grid, r, hc - hw, r, hc + hw, C['SAND_M'])
        grid[r, hc - hw:hc] = C['SAND_BRT']
        grid[r, hc:hc + hw + 1] = C['SAND_D']

    # Falling stream
    for r in range(30, 42):
        grid[r, hc] = C['SAND_BRT']

    # Sand pile at bottom
    draw_ellipse(grid, 44, hc, 3, 7, C['SAND_M'])
    grid[42:44, hc - 3:hc + 4] = C['SAND_BRT']

    apply_outline(grid, C['OUT'])
    return grid

# 6. VINYL RECORD PLAYER (prod_objects_0006)
def draw_vinyl_player() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'WOOD_D':    hex_to_rgba("#451A03"),
        'WOOD_M':    hex_to_rgba("#78350F"),
        'WOOD_L':    hex_to_rgba("#B45309"),
        'DECK':      hex_to_rgba("#CBD5E1"),
        'VINYL_BLK': hex_to_rgba("#18181B"),
        'VINYL_SHN': hex_to_rgba("#3F3F46"),
        'LABEL_RED': hex_to_rgba("#DC2626"),
        'LABEL_W':   hex_to_rgba("#FAFAFA"),
        'BRASS_M':   hex_to_rgba("#D97706"),
        'BRASS_L':   hex_to_rgba("#FDE047"),
        'KNOB_BLK':  hex_to_rgba("#27272A"),
        'LED_RED':   hex_to_rgba("#EF4444")
    }
    # Turntable wooden chassis (r=20..56, c=6..58)
    draw_rect(grid, 20, 6, 56, 58, C['WOOD_M'])
    grid[20, 6:59] = C['WOOD_L']
    grid[55:57, 6:59] = C['WOOD_D']
    grid[20:57, 6] = C['WOOD_L']
    grid[20:57, 58] = C['WOOD_D']

    # Top deck plate (r=22..48, c=8..56)
    draw_rect(grid, 22, 8, 48, 56, C['DECK'])

    # Front fascia controls (r=50..54)
    # Control knobs on bottom right
    for kc in [42, 48, 54]:
        draw_ellipse(grid, 52, kc, 2, 2, C['KNOB_BLK'])
        grid[52, kc] = C['BRASS_L']
    # Power indicator LED on left
    draw_ellipse(grid, 52, 12, 1, 1, C['LED_RED'])

    # Large Vinyl Platter shifted to left (center r=35, c=26, radius 13)
    pr, pc = 35, 26
    draw_ellipse(grid, pr, pc, 13, 13, C['VINYL_BLK'])
    # Sound grooves
    draw_ellipse(grid, pr, pc, 11, 11, C['VINYL_SHN'])
    draw_ellipse(grid, pr, pc, 9, 9, C['VINYL_BLK'])
    draw_ellipse(grid, pr, pc, 7, 7, C['VINYL_SHN'])
    draw_ellipse(grid, pr, pc, 5, 5, C['VINYL_BLK'])
    # Center record label & spindle
    draw_ellipse(grid, pr, pc, 4, 4, C['LABEL_RED'])
    draw_ellipse(grid, pr, pc, 1, 1, C['LABEL_W'])

    # Tonearm Assembly on right side (center pivot at r=26, c=48)
    draw_ellipse(grid, 26, 48, 3, 3, C['BRASS_M'])
    draw_ellipse(grid, 26, 48, 1, 1, C['BRASS_L'])
    # Tonearm curved brass rod reaching onto record at (36, 32)
    # Pivot down to (32, 46) then angle to (37, 34)
    for r in range(26, 33):
        grid[r, 47 - (r - 26) // 4] = C['BRASS_L']
    for i in range(12):
        rr = 32 + int(i * 0.5)
        cc = 46 - int(i * 1.1)
        grid[rr, cc] = C['BRASS_L']
        grid[rr, cc + 1] = C['BRASS_M']
    # Cartridge & stylus head at (37, 33)
    draw_rect(grid, 36, 32, 39, 35, C['KNOB_BLK'])
    grid[37, 33] = C['LABEL_RED']

    apply_outline(grid, C['OUT'])
    return grid

# 7. ANTIQUE LANTERN (prod_objects_0007)
def draw_antique_lantern() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#0F172A"),
        'IRON_DK': hex_to_rgba("#1E293B"),
        'IRON_M':  hex_to_rgba("#334155"),
        'IRON_L':  hex_to_rgba("#64748B"),
        'BRASS_D': hex_to_rgba("#92400E"),
        'BRASS_L': hex_to_rgba("#F59E0B"),
        'GLASS_BL':hex_to_rgba("#E0F2FE"),
        'FLAME_Y': hex_to_rgba("#FEF08A"),
        'FLAME_O': hex_to_rgba("#F97316"),
        'FLAME_R': hex_to_rgba("#EF4444"),
        'GLOW':    hex_to_rgba("#FDE68A"),
        'SHINE':   hex_to_rgba("#FFFFFF")
    }
    # Asymmetric Bail Handle swinging to the top-left (r=4..24, c=12..36)
    for deg in range(30, 190, 8):
        rad = np.radians(deg)
        hr = int(18 - np.sin(rad) * 14)
        hc = int(28 + np.cos(rad) * 16)
        if 0 <= hr < 64 and 0 <= hc < 64:
            draw_ellipse(grid, hr, hc, 1, 1, C['IRON_L'])

    # Top Ventilated Cap (r=14..22, c=24..40)
    draw_ellipse(grid, 14, 32, 3, 5, C['BRASS_L'])
    draw_rect(grid, 16, 24, 22, 40, C['IRON_M'])
    grid[16, 24:41] = C['IRON_L']
    # Vent louvers
    grid[19, 26:39] = C['IRON_DK']

    # Glass Hurricane Chimney (r=22..46, c=20..44)
    draw_rect(grid, 22, 20, 46, 44, C['GLASS_BL'])
    # Left and right side protective iron wire struts
    draw_rect(grid, 22, 18, 46, 20, C['IRON_M'])
    grid[22:47, 19] = C['IRON_L']
    draw_rect(grid, 22, 44, 46, 46, C['IRON_M'])
    grid[22:47, 45] = C['IRON_L']

    # Soft glowing aura inside chimney
    draw_ellipse(grid, 34, 32, 7, 7, C['GLOW'])

    # Burning Flame inside
    draw_ellipse(grid, 34, 32, 4, 3, C['FLAME_O'])
    draw_ellipse(grid, 35, 32, 2, 2, C['FLAME_Y'])
    grid[31, 32] = C['FLAME_R']
    # Glass reflection streak on right side
    for r in range(24, 38):
        grid[r, 41] = C['SHINE']

    # Oil burner wick base inside (r=42..46, c=28..36)
    draw_rect(grid, 42, 28, 46, 36, C['BRASS_D'])
    grid[42, 28:37] = C['BRASS_L']

    # Sturdy Iron Fuel Tank Base (r=46..58, c=14..50)
    draw_rect(grid, 46, 14, 58, 50, C['IRON_DK'])
    draw_rect(grid, 48, 16, 56, 48, C['IRON_M'])
    grid[46, 14:51] = C['IRON_L']
    grid[57:59, 14:51] = C['IRON_DK']

    # Brass fuel filler / wick knob on right side (r=49..53, c=49..54)
    draw_rect(grid, 49, 49, 53, 54, C['BRASS_L'])
    draw_ellipse(grid, 51, 53, 2, 1, C['BRASS_D'])

    apply_outline(grid, C['OUT'])
    return grid

# 8. MECHANICAL COMPASS (prod_objects_0008)
def draw_mechanical_compass() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'PARCH_L':   hex_to_rgba("#FEF3C7"),
        'PARCH_D':   hex_to_rgba("#D97706"),
        'MAP_SEA':   hex_to_rgba("#93C5FD"),
        'BRASS_DK':  hex_to_rgba("#78350F"),
        'BRASS_M':   hex_to_rgba("#B45309"),
        'BRASS_L':   hex_to_rgba("#FBBF24"),
        'BRASS_HI':  hex_to_rgba("#FEF08A"),
        'DIAL_W':    hex_to_rgba("#FFFFFF"),
        'DIAL_D':    hex_to_rgba("#475569"),
        'NEEDLE_R':  hex_to_rgba("#DC2626"),
        'NEEDLE_B':  hex_to_rgba("#1D4ED8"),
        'NEEDLE_HI': hex_to_rgba("#FCA5A5")
    }
    # Nautical Map Background: sea on top-left, parchment on rest
    draw_rect(grid, 0, 0, 63, 63, C['PARCH_L'])
    # Coastline on top-left
    for r in range(24):
        for c in range(24 - r):
            grid[r, c] = C['MAP_SEA']
    # Latitude lines on map
    grid[12, 0:64] = C['PARCH_D']
    grid[52, 0:64] = C['PARCH_D']
    grid[0:64, 18] = C['PARCH_D']

    # Top loop hinge ring (r=4..14, c=28..36)
    draw_ellipse(grid, 9, 32, 5, 5, C['BRASS_L'])
    draw_ellipse(grid, 9, 32, 2, 2, C['PARCH_L'])
    draw_rect(grid, 12, 30, 16, 34, C['BRASS_M'])

    # Circular Pocket Compass Casing (centered at r=36, c=32, radius 20)
    cr, cc = 36, 32
    draw_ellipse(grid, cr, cc, 20, 20, C['BRASS_DK'])
    draw_ellipse(grid, cr, cc, 18, 18, C['BRASS_M'])
    draw_ellipse(grid, cr - 1, cc - 1, 16, 16, C['BRASS_L'])

    # White Compass Dial Face (radius 14)
    draw_ellipse(grid, cr, cc, 14, 14, C['DIAL_W'])

    # Compass degree ring & markings
    for deg in range(0, 360, 30):
        rad = np.radians(deg)
        dr = int(cr + np.sin(rad) * 12)
        dc = int(cc + np.cos(rad) * 12)
        grid[dr, dc] = C['DIAL_D']

    # Compass Needle angled towards North-West (315 degrees: dr=-10, dc=-10)
    # North Arrow (Red)
    for s in range(1, 12):
        nr = cr - s
        nc = cc - s
        grid[nr, nc] = C['NEEDLE_R']
        if s > 2:
            grid[nr + 1, nc] = C['NEEDLE_HI']
            grid[nr, nc + 1] = C['NEEDLE_R']
    # South Arrow (Blue)
    for s in range(1, 11):
        sr = cr + s
        sc = cc + s
        grid[sr, sc] = C['NEEDLE_B']
        if s > 2:
            grid[sr - 1, sc] = C['NEEDLE_B']
            grid[sr, sc - 1] = C['BRASS_DK']

    # Center jewel pivot cap
    draw_ellipse(grid, cr, cc, 2, 2, C['BRASS_HI'])
    grid[cr, cc] = C['BRASS_DK']

    apply_outline(grid, C['OUT'])
    return grid

# 9. OLD TYPEWRITER (prod_objects_0009)
def draw_old_typewriter() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#042F2E"),
        'MINT_DK':   hex_to_rgba("#0F766E"),
        'MINT_M':    hex_to_rgba("#14B8A6"),
        'MINT_L':    hex_to_rgba("#5EEAD4"),
        'MINT_HI':   hex_to_rgba("#CCFBF1"),
        'KEY_BLK':   hex_to_rgba("#1E293B"),
        'KEY_W':     hex_to_rgba("#F8FAFC"),
        'PAPER_W':   hex_to_rgba("#FFFFFF"),
        'PAPER_S':   hex_to_rgba("#E2E8F0"),
        'RED_TXT':   hex_to_rgba("#E11D48"),
        'CHROME_L':  hex_to_rgba("#E2E8F0"),
        'CHROME_D':  hex_to_rgba("#64748B"),
        'ROLLER_BLK':hex_to_rgba("#0F172A")
    }
    # Tall silver carriage return lever on top-left (r=6..22, c=10..14)
    draw_ellipse(grid, 7, 10, 2, 2, C['CHROME_L'])
    for r in range(8, 23):
        grid[r, 11 + (r - 8) // 6] = C['CHROME_D']

    # Rolled Paper sheet standing out of platen roller (r=8..22, c=18..46)
    draw_rect(grid, 8, 18, 22, 46, C['PAPER_W'])
    grid[8, 18:47] = C['PAPER_S']
    grid[8:23, 18] = C['PAPER_S']
    # Typewritten lines on paper
    grid[12, 22:42:2] = C['KEY_BLK']
    grid[15, 22:38:2] = C['RED_TXT']
    grid[18, 22:44:2] = C['KEY_BLK']

    # Rubber Platen Roller (r=22..28, c=14..50)
    draw_rect(grid, 22, 14, 28, 50, C['ROLLER_BLK'])
    # Chrome carriage roller platen knobs on left & right
    draw_rect(grid, 22, 10, 28, 14, C['CHROME_L'])
    draw_rect(grid, 22, 50, 28, 54, C['CHROME_L'])

    # Mint Green Typewriter Main Body Chassis (r=28..56, c=8..56)
    draw_rect(grid, 28, 8, 56, 56, C['MINT_M'])
    grid[28, 8:57] = C['MINT_HI']
    grid[28:57, 8] = C['MINT_L']
    grid[28:57, 56] = C['MINT_DK']
    grid[55:57, 8:57] = C['MINT_DK']

    # Typebar basket arc cutout (r=29..36, c=22..42)
    draw_rect(grid, 29, 22, 36, 42, C['KEY_BLK'])
    for c in range(24, 41, 2):
        grid[30:35, c] = C['CHROME_D']

    # Slanted Keyboard Bed (r=38..52, c=12..52)
    draw_rect(grid, 38, 12, 52, 52, C['MINT_DK'])

    # 3 Staggered Rows of circular typewriter keys
    for kc in range(16, 49, 4):
        draw_ellipse(grid, 40, kc, 1, 1, C['KEY_W'])
    for kc in range(18, 47, 4):
        draw_ellipse(grid, 44, kc, 1, 1, C['KEY_W'])
    for kc in range(20, 45, 4):
        draw_ellipse(grid, 48, kc, 1, 1, C['KEY_W'])

    # Spacebar at bottom (r=51..53, c=22..42)
    draw_rect(grid, 51, 22, 53, 42, C['KEY_BLK'])
    grid[51, 22:43] = C['CHROME_L']

    apply_outline(grid, C['OUT'])
    return grid

# 10. ROTARY TELEPHONE (prod_objects_0010)
def draw_rotary_telephone() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1F1300"),
        'RED_DK':   hex_to_rgba("#881337"),
        'RED_M':    hex_to_rgba("#BE123C"),
        'RED_L':    hex_to_rgba("#F43F5E"),
        'RED_HI':   hex_to_rgba("#FDA4AF"),
        'DIAL_W':   hex_to_rgba("#F8FAFC"),
        'DIAL_CHR': hex_to_rgba("#CBD5E1"),
        'HOLE_BLK': hex_to_rgba("#1E293B"),
        'CHROME_M': hex_to_rgba("#94A3B8"),
        'CORD_BLK': hex_to_rgba("#0F172A"),
        'CORD_L':   hex_to_rgba("#334155"),
        'FOOT_BLK': hex_to_rgba("#09090B")
    }
    # Coiled Handset Cord spiraling on left side (r=18..48, c=4..12)
    for i in range(7):
        cr_loop = 22 + i * 4
        cc_loop = 8 + (i % 2) * 3
        draw_ellipse(grid, cr_loop, cc_loop, 2, 2, C['CORD_BLK'])
        grid[cr_loop, cc_loop] = C['CORD_L']

    # Handset lying horizontally across top (r=8..18, c=12..52)
    # Left earpiece bell
    draw_rect(grid, 8, 12, 18, 20, C['RED_M'])
    grid[8, 12:21] = C['RED_HI']
    grid[8:19, 12] = C['RED_L']
    # Right mouthpiece bell
    draw_rect(grid, 8, 44, 18, 52, C['RED_M'])
    grid[8, 44:53] = C['RED_HI']
    grid[8:19, 52] = C['RED_DK']
    # Center handle bar connecting bells
    draw_rect(grid, 11, 20, 15, 44, C['RED_M'])
    grid[11, 20:45] = C['RED_HI']

    # Chrome cradle prongs supporting handset (r=18..22)
    draw_rect(grid, 18, 22, 22, 26, C['CHROME_M'])
    draw_rect(grid, 18, 38, 22, 42, C['CHROME_M'])

    # Trapezoidal Phone Base Body (r=22..54, c=14..50)
    for r in range(22, 55):
        t = (r - 22) / 32.0
        hw = int(14 + t * 4) # width expands from 28 to 36
        draw_rect(grid, r, 32 - hw, r, 32 + hw, C['RED_M'])
        grid[r, 32 - hw] = C['RED_L']
        grid[r, 32 + hw] = C['RED_DK']
    grid[22, 18:47] = C['RED_HI']

    # Bottom rubber feet
    draw_rect(grid, 54, 16, 56, 22, C['FOOT_BLK'])
    draw_rect(grid, 54, 42, 56, 48, C['FOOT_BLK'])

    # Chrome & White Rotary Dial Wheel (centered at r=38, c=32, radius 10)
    dr, dc = 38, 32
    draw_ellipse(grid, dr, dc, 10, 10, C['CHROME_M'])
    draw_ellipse(grid, dr, dc, 8, 8, C['DIAL_W'])

    # 10 Circular finger holes around dial
    for deg in range(30, 310, 28):
        rad = np.radians(deg)
        fr = int(dr + np.sin(rad) * 6)
        fc = int(dc + np.cos(rad) * 6)
        grid[fr, fc] = C['HOLE_BLK']

    # Chrome finger stop hook at bottom-right
    grid[43:46, 38] = C['CHROME_M']

    # Dial center red cap
    draw_ellipse(grid, dr, dc, 3, 3, C['RED_M'])
    grid[dr, dc] = C['RED_HI']

    apply_outline(grid, C['OUT'])
    return grid

OBJECTS_ARTWORKS = [
    ("prod_objects_0001", "Retro Cassette",        "objects", draw_retro_cassette),
    ("prod_objects_0002", "Vintage Camera",        "objects", draw_vintage_camera),
    ("prod_objects_0003", "Terrarium",             "objects", draw_terrarium),
    ("prod_objects_0004", "Pocket Watch",          "objects", draw_pocket_watch),
    ("prod_objects_0005", "Hourglass",             "objects", draw_hourglass),
    ("prod_objects_0006", "Vinyl Record Player",   "objects", draw_vinyl_player),
    ("prod_objects_0007", "Antique Lantern",       "objects", draw_antique_lantern),
    ("prod_objects_0008", "Mechanical Compass",    "objects", draw_mechanical_compass),
    ("prod_objects_0009", "Old Typewriter",        "objects", draw_old_typewriter),
    ("prod_objects_0010", "Rotary Telephone",      "objects", draw_rotary_telephone),
]

