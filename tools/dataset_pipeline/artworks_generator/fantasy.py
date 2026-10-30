"""
Fantasy category artwork generators (prod_fantasy_0001 to prod_fantasy_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. WIZARD POTION (prod_fantasy_0001)
def draw_wizard_potion() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#1A0B2E"),
        'VIO_LGT': hex_to_rgba("#E9D5FF"),
        'VIO_BRT': hex_to_rgba("#C084FC"),
        'VIO_MID': hex_to_rgba("#9333EA"),
        'VIO_DRK': hex_to_rgba("#581C87"),
        'GLASS_W': hex_to_rgba("#FFFFFF"),
        'GLASS_CY':hex_to_rgba("#67E8F9"),
        'GOLD_BRT':hex_to_rgba("#FDE047"),
        'GOLD_MID':hex_to_rgba("#D97706"),
        'GOLD_DRK':hex_to_rgba("#78350F"),
        'CORK_L':  hex_to_rgba("#D4A373"),
        'CORK_D':  hex_to_rgba("#8C5835"),
    }
    center_r, center_c = 38, 32
    for r in range(64):
        for c in range(64):
            dr, dc = r - center_r, c - center_c
            if (dr*dr + dc*dc <= 256) or (r >= 14 and r <= 24 and abs(dc) <= 4) or (r >= 12 and r <= 14 and abs(dc) <= 6):
                grid[r, c] = C['VIO_DRK']

    for r in range(6, 13):
        for c in range(29, 35): grid[r, c] = C['CORK_L'] if c <= 32 else C['CORK_D']

    for r in range(28, 53):
        for c in range(17, 48):
            dr, dc = r - center_r, c - center_c
            if dr*dr + dc*dc <= 220:
                if r <= 31: grid[r, c] = C['VIO_LGT']
                elif dr*dr + dc*dc <= 64: grid[r, c] = C['VIO_BRT']
                elif r <= 42: grid[r, c] = C['VIO_MID']
                else: grid[r, c] = C['VIO_DRK']

    for br, bc in [(34, 27), (38, 36), (42, 29), (45, 34)]:
        grid[br, bc] = C['GLASS_W']
        grid[br+1, bc] = C['VIO_LGT']

    for r in range(26, 44):
        for c in range(19, 25):
            dr, dc = r - center_r, c - center_c
            if 180 <= dr*dr + dc*dc <= 240 and dc < 0 and dr < 4:
                grid[r, c] = C['GLASS_W']

    for r in range(50, 58):
        for c in range(20, 44):
            if r >= 54 or (abs(c - 32) >= 12 and (r - 50)**2 + (abs(c-32)-12)**2 <= 16):
                grid[r, c] = C['GOLD_BRT'] if r == 55 else (C['GOLD_DRK'] if r >= 57 else C['GOLD_MID'])

    apply_outline(grid, C['OUT'])
    return grid

# 2. DRAGON EGG (prod_fantasy_0002)
def draw_dragon_egg() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#042F2E"),
        'GOLD_L':  hex_to_rgba("#FEF08A"),
        'GOLD_M':  hex_to_rgba("#FACC15"),
        'GOLD_D':  hex_to_rgba("#CA8A04"),
        'EMER_L':  hex_to_rgba("#34D399"),
        'EMER_M':  hex_to_rgba("#059669"),
        'EMER_D':  hex_to_rgba("#065F46"),
        'TEAL_L':  hex_to_rgba("#2DD4BF"),
        'TEAL_D':  hex_to_rgba("#0F766E"),
        'EMBER_R': hex_to_rgba("#EF4444"),
        'EMBER_O': hex_to_rgba("#F97316"),
        'ROCK_D':  hex_to_rgba("#1F2937"),
        'ROCK_BLK':hex_to_rgba("#111827"),
        'SHINE':   hex_to_rgba("#FFFFFF")
    }
    # Obsidian Nest at bottom (r=48..60, c=12..52)
    draw_ellipse(grid, 54, 32, 7, 22, C['ROCK_D'])
    grid[54:60, 16:48] = C['ROCK_BLK']
    # Glowing embers in nest
    for r, c in [(52, 20), (50, 26), (53, 38), (51, 44)]:
        draw_ellipse(grid, r, c, 2, 3, C['EMBER_O'])
        grid[r, c] = C['EMBER_R']

    # Egg shape (tapered oval centered r=34, c=32, rad_r=18, rad_c=14)
    for r in range(16, 52):
        t = (r - 16) / 36.0
        hw = int(np.sin(t * np.pi) * 14 * (1.2 - t * 0.35))
        for c in range(32 - hw, 32 + hw + 1):
            grid[r, c] = C['EMER_M']

    # Overlapping Scaled Pattern on egg
    for row_idx, r in enumerate(range(20, 50, 4)):
        c_offset = 2 if row_idx % 2 == 0 else 0
        for c in range(20 + c_offset, 46, 4):
            if grid[r, c, 3] > 0:
                # Scale arch
                draw_ellipse(grid, r, c, 3, 3, C['EMER_L'])
                grid[r, c] = C['GOLD_M'] if c <= 32 else C['TEAL_L']
                grid[r+2, c] = C['EMER_D']

    # Specular magical highlight on upper left
    draw_ellipse(grid, 24, 26, 4, 3, C['SHINE'])
    grid[23, 25] = C['GOLD_L']

    apply_outline(grid, C['OUT'])
    return grid

# 3. MAGIC SPELLBOOK (prod_fantasy_0003)
def draw_magic_spellbook() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0B0F19"),
        'LEATHER_L':hex_to_rgba("#78350F"),
        'LEATHER_M':hex_to_rgba("#451A03"),
        'LEATHER_D':hex_to_rgba("#290F02"),
        'PAGE_W':   hex_to_rgba("#FEF3C7"),
        'PAGE_S':   hex_to_rgba("#D97706"),
        'GOLD_L':   hex_to_rgba("#FDE047"),
        'GOLD_M':   hex_to_rgba("#EAB308"),
        'RUNE_CY':  hex_to_rgba("#67E8F9"),
        'RUNE_BL':  hex_to_rgba("#06B6D4"),
        'RUNE_GLW': hex_to_rgba("#FFFFFF"),
        'RIBBON_R': hex_to_rgba("#DC2626"),
        'RIBBON_D': hex_to_rgba("#991B1B")
    }
    # Isometric/tilted closed ancient tome (r=16..50, c=14..52)
    # Parchment Pages on bottom & right edges
    draw_rect(grid, 22, 44, 48, 49, C['PAGE_W'])
    for r in range(22, 49, 2): grid[r, 48] = C['PAGE_S']
    draw_rect(grid, 46, 18, 50, 48, C['PAGE_W'])

    # Front Leather Cover (r=18..46, c=14..45)
    draw_rect(grid, 18, 14, 46, 45, C['LEATHER_M'])
    grid[18:47, 14:18] = C['LEATHER_D'] # spine
    grid[18, 14:46] = C['LEATHER_L']

    # Four Ornate Golden Corner Brackets
    corners = [(18, 18), (18, 41), (42, 18), (42, 41)]
    for cr, cc in corners:
        draw_rect(grid, cr, cc, cr+4, cc+4, C['GOLD_M'])
        grid[cr+1, cc+1] = C['GOLD_L']

    # Glowing Arcane Rune Symbol in center (centered r=32, c=30, radius 8)
    draw_ellipse(grid, 32, 30, 8, 8, C['RUNE_BL'])
    draw_ellipse(grid, 32, 30, 6, 6, C['LEATHER_M'])
    # Rune cross & star
    grid[28:37, 30] = C['RUNE_CY']
    grid[32, 26:35] = C['RUNE_CY']
    grid[32, 30] = C['RUNE_GLW']

    # Red Silk Bookmark Ribbon hanging out at bottom (r=48..58, c=36..40)
    for r in range(48, 58):
        grid[r, 38] = C['RIBBON_R']
        grid[r, 39] = C['RIBBON_D']
    grid[57, 37] = C['RIBBON_R']
    grid[57, 40] = C['RIBBON_D']

    apply_outline(grid, C['OUT'])
    return grid

# 4. CRYSTAL CAVERN (prod_fantasy_0004)
def draw_crystal_cavern() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#0A0612"),
        'ROCK_DK': hex_to_rgba("#18122B"),
        'ROCK_M':  hex_to_rgba("#322659"),
        'PORTAL':  hex_to_rgba("#4C1D95"),
        'STAR':    hex_to_rgba("#DDD6FE"),
        'AMETH_L': hex_to_rgba("#E9D5FF"),
        'AMETH_M': hex_to_rgba("#A855F7"),
        'AMETH_D': hex_to_rgba("#6B21A8"),
        'CYAN_L':  hex_to_rgba("#67E8F9"),
        'CYAN_M':  hex_to_rgba("#06B6D4"),
        'CYAN_D':  hex_to_rgba("#0E7490"),
        'SPARKLE': hex_to_rgba("#FFFFFF")
    }
    # Cavern frame: Heavy rock arches on top-left and bottom-left
    # Top-left stalactites
    for c in range(4, 28):
        h = int(18 - c * 0.5 + ((c * 7) % 5))
        draw_rect(grid, 4, c, 4 + h, c, C['ROCK_M'])
        grid[4:4 + h - 2, c] = C['ROCK_DK']
        
    # Rocky cavern floor (r=52..62, c=4..60)
    draw_rect(grid, 54, 4, 62, 60, C['ROCK_DK'])
    grid[52:55, 6:58] = C['ROCK_M']

    # Background arch / opening on left (r=22..48, c=8..28)
    draw_ellipse(grid, 35, 18, 12, 9, C['PORTAL'])
    grid[26, 16] = C['STAR']
    grid[38, 22] = C['STAR']

    # Towering Amethyst crystal clusters on right side (r=14..54, c=34..58)
    # Giant crystal 1 (c=44..52, r=14..54)
    for r in range(14, 54):
        hw = int(4 - (r - 14) * 0.05) if r > 20 else int((r - 14) * 0.6)
        draw_rect(grid, r, 48 - hw, r, 48 + hw, C['AMETH_M'])
        grid[r, 48 - hw:48] = C['AMETH_L']
        grid[r, 48:48 + hw + 1] = C['AMETH_D']
    grid[14:18, 48] = C['SPARKLE']

    # Cyan crystal 2 leaning right (c=52..60, r=26..54)
    for r in range(26, 54):
        hw = int(3 - (r - 26) * 0.04) if r > 32 else int((r - 26) * 0.5)
        draw_rect(grid, r, 56 - hw, r, 56 + hw, C['CYAN_M'])
        grid[r, 56 - hw:56] = C['CYAN_L']
        grid[r, 56:56 + hw + 1] = C['CYAN_D']

    # Cyan crystal 3 leaning left (c=32..40, r=24..54)
    for r in range(24, 54):
        hw = int(3 - (r - 24) * 0.04) if r > 30 else int((r - 24) * 0.5)
        draw_rect(grid, r, 36 - hw, r, 36 + hw, C['CYAN_M'])
        grid[r, 36 - hw:36] = C['CYAN_L']
        grid[r, 36:36 + hw + 1] = C['CYAN_D']

    # Floor crystal cluster on left (r=46..54, c=12..22)
    for r in range(46, 54):
        grid[r, 14:17] = C['AMETH_L']
        grid[r, 18:21] = C['CYAN_L']

    # Sparkles
    for r, c in [(12, 42), (20, 30), (30, 60), (42, 28)]:
        grid[r, c] = C['SPARKLE']

    apply_outline(grid, C['OUT'])
    return grid

# 5. TREASURE CHEST (prod_fantasy_0005)
def draw_treasure_chest() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#180D03"),
        'WOOD_L':  hex_to_rgba("#9A3412"),
        'WOOD_M':  hex_to_rgba("#78350F"),
        'WOOD_D':  hex_to_rgba("#451A03"),
        'GOLD_BR': hex_to_rgba("#FEF08A"),
        'GOLD_M':  hex_to_rgba("#FACC15"),
        'GOLD_D':  hex_to_rgba("#CA8A04"),
        'COIN':    hex_to_rgba("#EAB308"),
        'RUBY':    hex_to_rgba("#EF4444"),
        'EMERALD': hex_to_rgba("#10B981"),
        'SAPPHIRE':hex_to_rgba("#3B82F6"),
        'IRON_BND':hex_to_rgba("#334155"),
        'IRON_LGT':hex_to_rgba("#64748B"),
        'SPARKLE': hex_to_rgba("#FFFFFF")
    }
    # Open treasure chest viewed from slight high angle
    # Chest Base Box (r=36..54, c=14..50)
    draw_rect(grid, 36, 14, 54, 50, C['WOOD_M'])
    grid[36:55, 14:18] = C['WOOD_D']
    # Iron reinforcement bands
    for bc in [14, 30, 47]:
        draw_rect(grid, 36, bc, 54, bc+3, C['IRON_BND'])
        grid[36:55, bc] = C['IRON_LGT']

    # Open Dome Lid tilted backwards (r=16..32, c=12..52)
    draw_ellipse(grid, 22, 32, 8, 20, C['WOOD_D'])
    draw_ellipse(grid, 20, 32, 7, 19, C['WOOD_L'])
    # Lid iron bands
    for bc in [16, 31, 46]:
        draw_ellipse(grid, 20, bc, 6, 2, C['IRON_BND'])

    # Overflowing Gold Coins & Jewels inside chest cavity (r=30..42, c=16..48)
    draw_ellipse(grid, 36, 32, 6, 16, C['COIN'])
    for r in range(32, 42):
        for c in range(18, 46):
            if (r + c) % 2 == 0: grid[r, c] = C['GOLD_BR']
            elif (r + c) % 3 == 0: grid[r, c] = C['GOLD_M']
            elif (r * c) % 7 == 0: grid[r, c] = C['GOLD_D']

    # Sparkling Gemstones scattered in coins
    gems = [(34, 24, C['RUBY']), (36, 38, C['EMERALD']), (33, 32, C['SAPPHIRE']), (38, 28, C['RUBY'])]
    for gr, gc, col in gems:
        draw_ellipse(grid, gr, gc, 2, 2, col)
        grid[gr-1, gc] = C['SPARKLE']

    # Golden Keyhole Lock on front (r=42..46, c=30..34)
    draw_ellipse(grid, 44, 32, 3, 3, C['GOLD_M'])
    grid[44, 32] = C['OUT']
    grid[45, 32] = C['OUT']

    apply_outline(grid, C['OUT'])
    return grid

# 6. WIZARD HAT & WAND (prod_fantasy_0006)
def draw_wizard_hat_wand() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C061A"),
        'HAT_D':    hex_to_rgba("#3B0764"),
        'HAT_M':    hex_to_rgba("#581C87"),
        'HAT_L':    hex_to_rgba("#7E22CE"),
        'HAT_BRT':  hex_to_rgba("#A855F7"),
        'GOLD_L':   hex_to_rgba("#FEF08A"),
        'GOLD_M':   hex_to_rgba("#FACC15"),
        'GOLD_D':   hex_to_rgba("#CA8A04"),
        'WAND_WOD': hex_to_rgba("#78350F"),
        'WAND_TIP': hex_to_rgba("#FDE047"),
        'SPARKLE':  hex_to_rgba("#FFFFFF"),
        'MAGIC_CY': hex_to_rgba("#38BDF8")
    }
    # Wide Hat Brim at bottom (r=44..54, c=8..56)
    draw_ellipse(grid, 48, 32, 5, 24, C['HAT_M'])
    grid[48:54, 8:57] = C['HAT_D']
    grid[46:49, 12:52] = C['HAT_L']

    # Tall Pointed Conical Hat Body curving left (r=10..46)
    for r in range(12, 46):
        t = (r - 12) / 34.0
        hw = int(2 + t * 14)
        c_center = int(26 + (r - 12) * 0.18)
        draw_rect(grid, r, c_center - hw, r, c_center + hw, C['HAT_M'])
        grid[r, c_center - hw:c_center] = C['HAT_L']
        grid[r, c_center:c_center + hw + 1] = C['HAT_D']

    # Curled tip of hat (r=8..14, c=20..28)
    draw_ellipse(grid, 10, 24, 4, 5, C['HAT_L'])

    # Gold Buckle Band around hat crown (r=42..46, c=18..46)
    draw_rect(grid, 42, 18, 46, 46, C['GOLD_D'])
    draw_rect(grid, 41, 28, 47, 36, C['GOLD_M'])
    draw_rect(grid, 43, 30, 45, 34, C['HAT_D']) # buckle hole

    # Golden Crescent Moons & Stars on hat
    draw_ellipse(grid, 22, 28, 3, 3, C['GOLD_M'])
    draw_ellipse(grid, 22, 29, 2, 2, C['HAT_L']) # moon cutout
    grid[32, 24] = C['GOLD_L']
    grid[36, 38] = C['GOLD_L']

    # Wooden Magic Wand crossed in front (from (56, 48) to (24, 16))
    for i in range(36):
        wr = int(56 - i * 0.9)
        wc = int(48 - i * 0.9)
        draw_rect(grid, wr, wc - 1, wr, wc + 1, C['WAND_WOD'])

    # Glowing Magic Wand Tip (at (24, 16))
    draw_ellipse(grid, 24, 16, 3, 3, C['WAND_TIP'])
    grid[24, 16] = C['SPARKLE']

    # Burst of Magical Sparks radiating from wand tip
    sparks = [(18, 12), (16, 20), (22, 8), (28, 10), (14, 16), (20, 24)]
    for sr, sc in sparks:
        draw_ellipse(grid, sr, sc, 1, 1, C['MAGIC_CY'])
        grid[sr, sc] = C['SPARKLE']

    apply_outline(grid, C['OUT'])
    return grid

# 7. FLYING PEGASUS (prod_fantasy_0007)
def draw_flying_pegasus() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'SKY_IND':  hex_to_rgba("#1E1B4B"),
        'SKY_PUR':  hex_to_rgba("#4C1D95"),
        'CLOUD_P':  hex_to_rgba("#7C3AED"),
        'CLOUD_L':  hex_to_rgba("#C084FC"),
        'HORSE_W':  hex_to_rgba("#FFFFFF"),
        'HORSE_S':  hex_to_rgba("#CBD5E1"),
        'HORSE_D':  hex_to_rgba("#94A3B8"),
        'MANE_CY':  hex_to_rgba("#38BDF8"),
        'MANE_BL':  hex_to_rgba("#0284C7"),
        'WING_W':   hex_to_rgba("#F8FAFC"),
        'WING_CY':  hex_to_rgba("#7DD3FC"),
        'HOOF_G':   hex_to_rgba("#FACC15")
    }
    # Mystical Twilight Sky (r=0..64)
    for r in range(64):
        grid[r, :] = C['SKY_IND'] if r < 36 else C['SKY_PUR']

    # Glowing Dream Clouds at bottom
    draw_ellipse(grid, 54, 20, 8, 20, C['CLOUD_P'])
    draw_ellipse(grid, 56, 48, 7, 18, C['CLOUD_L'])

    # Pegasus Horse Body galloping right (r=26..42, c=18..44)
    draw_ellipse(grid, 34, 30, 8, 13, C['HORSE_W'])
    grid[36:42, 22:38] = C['HORSE_S']

    # Rearing Forelegs (r=30..48, c=38..52)
    for r in range(32, 48):
        c_leg = int(36 + (r - 32) * 0.9)
        draw_rect(grid, r, c_leg - 1, r, c_leg + 2, C['HORSE_W'])
    # Golden front hooves
    draw_rect(grid, 46, 48, 49, 52, C['HOOF_G'])

    # Back Legs tucked in flight (r=36..52, c=14..26)
    for r in range(36, 50):
        c_leg = int(22 - (r - 36) * 0.5)
        draw_rect(grid, r, c_leg - 1, r, c_leg + 2, C['HORSE_S'])
    draw_rect(grid, 48, 14, 51, 17, C['HOOF_G'])

    # Horse Neck & Head arched proudly (r=14..30, c=34..48)
    draw_ellipse(grid, 22, 40, 7, 6, C['HORSE_W'])
    draw_ellipse(grid, 18, 44, 4, 5, C['HORSE_W'])
    grid[17, 45] = C['OUT'] # eye
    grid[20, 48] = C['HORSE_S'] # muzzle

    # Flowing Cyan Mane & Tail
    for r in range(16, 28):
        grid[r, 36 - (r - 16) // 3] = C['MANE_CY']
    # Tail streaming behind left
    for r in range(32, 46):
        grid[r, int(18 - (r - 32) * 0.8)] = C['MANE_CY']
        grid[r, int(19 - (r - 32) * 0.8)] = C['MANE_BL']

    # Huge Majestic Wings Spread High (r=4..28, c=14..38)
    # Wing primary curve
    for deg in range(30, 160, 10):
        rad = np.radians(deg)
        wr = int(26 - np.sin(rad) * 18)
        wc = int(28 - np.cos(rad) * 14)
        draw_ellipse(grid, wr, wc, 4, 3, C['WING_W'])
        grid[wr + 1, wc] = C['WING_CY']

    apply_outline(grid, C['OUT'])
    return grid

# 8. EXCALIBUR IN STONE (prod_fantasy_0008)
def draw_excalibur_in_stone() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C1A30"),
        'ROCK_L':   hex_to_rgba("#64748B"),
        'ROCK_M':   hex_to_rgba("#334155"),
        'ROCK_D':   hex_to_rgba("#1E293B"),
        'MOSS':     hex_to_rgba("#16A34A"),
        'BLADE_W':  hex_to_rgba("#FFFFFF"),
        'BLADE_S':  hex_to_rgba("#CBD5E1"),
        'RUNE_CY':  hex_to_rgba("#38BDF8"),
        'GOLD_POM': hex_to_rgba("#FACC15"),
        'GOLD_GRD': hex_to_rgba("#EAB308"),
        'HILT_BLU': hex_to_rgba("#1D4ED8"),
        'RAY_LGT':  hex_to_rgba("#BAE6FD")
    }
    # Beams of Ethereal Light shining down from top
    for r in range(0, 36):
        for c in range(24, 40):
            if (r + c) % 4 == 0:
                grid[r, c] = C['RAY_LGT']

    # Ancient Mossy Stone Boulder (r=38..62, c=10..54)
    draw_ellipse(grid, 50, 32, 12, 22, C['ROCK_M'])
    draw_ellipse(grid, 46, 32, 8, 18, C['ROCK_L'])
    grid[52:63, 12:53] = C['ROCK_D']
    # Moss patches on stone
    for mr, mc in [(42, 20), (44, 44), (48, 16), (46, 38)]:
        draw_ellipse(grid, mr, mc, 3, 4, C['MOSS'])

    # Excalibur Steel Blade embedded in stone (r=18..42, c=30..34)
    draw_rect(grid, 18, 31, 42, 33, C['BLADE_W'])
    grid[18:43, 33] = C['BLADE_S']
    # Glowing Runic Inscriptions on blade (c=32)
    for r in [22, 26, 30, 34]:
        grid[r, 32] = C['RUNE_CY']

    # Ornate Golden Crossguard (r=16..19, c=20..44)
    draw_rect(grid, 17, 20, 19, 44, C['GOLD_GRD'])
    draw_ellipse(grid, 18, 20, 2, 2, C['GOLD_POM'])
    draw_ellipse(grid, 18, 44, 2, 2, C['GOLD_POM'])

    # Hilt Grip wrapped in royal blue leather (r=8..17, c=31..33)
    draw_rect(grid, 8, 31, 16, 33, C['HILT_BLU'])
    # Gold wire ribs
    for r in [10, 12, 14]:
        grid[r, 31:34] = C['GOLD_POM']

    # Crowned Golden Pommel at top (r=4..8, c=30..34)
    draw_ellipse(grid, 6, 32, 3, 3, C['GOLD_POM'])
    grid[6, 32] = C['RUNE_CY'] # blue gem in pommel

    apply_outline(grid, C['OUT'])
    return grid

# 9. CRYSTAL BALL (prod_fantasy_0009)
def draw_crystal_ball() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0A0612"),
        'CLOTH_D':  hex_to_rgba("#1E1B4B"),
        'CLOTH_M':  hex_to_rgba("#312E81"),
        'BRASS_L':  hex_to_rgba("#FACC15"),
        'BRASS_M':  hex_to_rgba("#CA8A04"),
        'BRASS_D':  hex_to_rgba("#78350F"),
        'ORB_W':    hex_to_rgba("#FFFFFF"),
        'ORB_CY':   hex_to_rgba("#A5F3FC"),
        'ORB_BL':   hex_to_rgba("#38BDF8"),
        'ORB_PR':   hex_to_rgba("#C084FC"),
        'ORB_MAG':  hex_to_rgba("#E879F9"),
        'CARD_W':   hex_to_rgba("#FEF08A"),
        'CARD_D':   hex_to_rgba("#B45309")
    }
    # Velvet Altar Cloth with folds at bottom (r=48..64, c=4..60)
    draw_ellipse(grid, 58, 32, 6, 28, C['CLOTH_M'])
    grid[54:64, 8:57] = C['CLOTH_D']

    # Divination Tarot Cards resting on table (r=50..58, c=8..22)
    draw_rect(grid, 52, 10, 58, 20, C['CARD_W'])
    draw_rect(grid, 53, 11, 57, 19, C['CARD_D'])

    # Ornate Brass Dragon Claw Tripod Stand (r=38..54, c=16..48)
    # Pedestal ring under sphere
    draw_ellipse(grid, 40, 32, 3, 14, C['BRASS_M'])
    grid[39, 20:45] = C['BRASS_L']
    # 3 Curved Brass Legs
    draw_rect(grid, 42, 20, 52, 23, C['BRASS_M']) # left leg
    draw_rect(grid, 42, 41, 52, 44, C['BRASS_M']) # right leg
    draw_rect(grid, 42, 31, 54, 33, C['BRASS_D']) # center leg

    # Perfect Spherical Crystal Ball (center r=24, c=32, radius 16)
    cr, cc = 24, 32
    draw_ellipse(grid, cr, cc, 16, 16, C['ORB_CY'])

    # Swirling Cosmic Mist & Magic Nebula inside sphere
    for r in range(cr - 15, cr + 16):
        for c in range(cc - 15, cc + 16):
            dr, dc = (r - cr) / 16.0, (c - cc) / 16.0
            dist_sq = dr*dr + dc*dc
            if dist_sq <= 1.0:
                # Nebula spiral pattern
                angle = np.arctan2(dr, dc)
                val = np.sin(angle * 3 + dist_sq * 5)
                if val > 0.4:
                    grid[r, c] = C['ORB_MAG']
                elif val > 0.0:
                    grid[r, c] = C['ORB_PR']
                elif val > -0.5:
                    grid[r, c] = C['ORB_BL']

    # Specular Glass Sheen Crescent Highlight on top-left
    for deg in range(110, 160, 5):
        rad = np.radians(deg)
        hr = int(cr - np.sin(rad) * 12)
        hc = int(cc - np.cos(rad) * 12)
        draw_ellipse(grid, hr, hc, 2, 2, C['ORB_W'])

    apply_outline(grid, C['OUT'])
    return grid

# 10. FAIRY MUSHROOM HOUSE (prod_fantasy_0010)
def draw_fairy_mushroom_house() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C0608"),
        'GRASS_M':  hex_to_rgba("#16A34A"),
        'GRASS_L':  hex_to_rgba("#4ADE80"),
        'CAP_RED':  hex_to_rgba("#DC2626"),
        'CAP_D':    hex_to_rgba("#991B1B"),
        'SPOT_W':   hex_to_rgba("#FFFFFF"),
        'STEM_CRM': hex_to_rgba("#FEF3C7"),
        'STEM_SHD': hex_to_rgba("#FDE68A"),
        'DOOR_WOD': hex_to_rgba("#78350F"),
        'WIN_GLOW': hex_to_rgba("#FACC15"),
        'CHIMNEY':  hex_to_rgba("#475569"),
        'SMOKE':    hex_to_rgba("#CBD5E1")
    }
    # Mossy Enchanted Ground (r=50..64)
    draw_ellipse(grid, 56, 32, 8, 30, C['GRASS_M'])
    grid[48:54, 10:54] = C['GRASS_L']

    # Mushroom House Stem Wall (r=28..52, c=20..44)
    draw_rect(grid, 28, 22, 52, 42, C['STEM_CRM'])
    grid[28:53, 34:43] = C['STEM_SHD']

    # Round Wooden Door at bottom (r=38..52, c=28..36)
    draw_ellipse(grid, 42, 32, 6, 5, C['DOOR_WOD'])
    draw_rect(grid, 42, 27, 52, 37, C['DOOR_WOD'])
    # Gold door handle
    grid[46, 35] = C['WIN_GLOW']

    # Glowing Round Windows on sides
    draw_ellipse(grid, 34, 25, 3, 3, C['WIN_GLOW'])
    draw_ellipse(grid, 34, 39, 3, 3, C['WIN_GLOW'])

    # Giant Red Mushroom Cap Roof (domed r=10..32, c=8..56)
    draw_ellipse(grid, 22, 32, 12, 24, C['CAP_RED'])
    grid[24:32, 8:57] = C['CAP_D']

    # White Toadstool Spots on Cap
    spots = [(16, 24), (14, 38), (18, 16), (22, 46), (18, 32), (24, 28)]
    for sr, sc in spots:
        draw_ellipse(grid, sr, sc, 3, 3, C['SPOT_W'])

    # Stone Chimney on right cap (r=6..16, c=42..46)
    draw_rect(grid, 8, 42, 18, 46, C['CHIMNEY'])
    # Puffs of Smoke curling up (r=2..8, c=44..52)
    draw_ellipse(grid, 4, 46, 2, 3, C['SMOKE'])
    draw_ellipse(grid, 2, 50, 2, 2, C['SMOKE'])

    apply_outline(grid, C['OUT'])
    return grid

FANTASY_ARTWORKS = [
    ("prod_fantasy_0001", "Wizard Potion",          "fantasy", draw_wizard_potion),
    ("prod_fantasy_0002", "Dragon Egg",              "fantasy", draw_dragon_egg),
    ("prod_fantasy_0003", "Magic Spellbook",         "fantasy", draw_magic_spellbook),
    ("prod_fantasy_0004", "Crystal Cavern",          "fantasy", draw_crystal_cavern),
    ("prod_fantasy_0005", "Treasure Chest",          "fantasy", draw_treasure_chest),
    ("prod_fantasy_0006", "Wizard Hat & Wand",       "fantasy", draw_wizard_hat_wand),
    ("prod_fantasy_0007", "Flying Pegasus",          "fantasy", draw_flying_pegasus),
    ("prod_fantasy_0008", "Sword in Stone",          "fantasy", draw_excalibur_in_stone),
    ("prod_fantasy_0009", "Crystal Ball",            "fantasy", draw_crystal_ball),
    ("prod_fantasy_0010", "Fairy Mushroom House",    "fantasy", draw_fairy_mushroom_house),
]
