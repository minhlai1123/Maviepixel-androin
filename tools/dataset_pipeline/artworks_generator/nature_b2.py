"""
Nature category artwork generators: prod_nature_0011 to prod_nature_0050 (40 artworks).
All artworks strictly maintain 10-15 colors, clean pixel-art outlines, and distinct silhouettes.
"""

import numpy as np
from .common import (
    hex_to_rgba, apply_outline, draw_ellipse, draw_rect,
    draw_circle, draw_ring, draw_line, draw_triangle
)

# 11. CANYON SUNRISE (prod_nature_0011)
def draw_canyon_sunrise() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'SKY_GOLD':  hex_to_rgba("#FEF08A"),
        'SKY_AMB':   hex_to_rgba("#FBBF24"),
        'SKY_ORG':   hex_to_rgba("#F97316"),
        'SUN':       hex_to_rgba("#FFFFFF"),
        'CLIFF_L':   hex_to_rgba("#EA580C"),
        'CLIFF_M':   hex_to_rgba("#C2410C"),
        'CLIFF_D':   hex_to_rgba("#9A3412"),
        'CLIFF_DK':  hex_to_rgba("#7C2D12"),
        'RIVER_L':   hex_to_rgba("#38BDF8"),
        'RIVER_D':   hex_to_rgba("#0284C7"),
        'CACTUS':    hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 16, 63, C['SKY_GOLD'])
    draw_rect(grid, 16, 0, 26, 63, C['SKY_AMB'])
    draw_rect(grid, 26, 0, 36, 63, C['SKY_ORG'])
    draw_circle(grid, 18, 32, 7, C['SUN'])
    # Left canyon wall
    for r in range(24, 64):
        w = 12 + int((r - 24) * 0.7)
        grid[r, 0:w] = C['CLIFF_DK'] if r > 45 else C['CLIFF_D']
        if w > 4: grid[r, w-3:w] = C['CLIFF_M']
    # Right canyon wall
    for r in range(20, 64):
        w = 16 + int((r - 20) * 0.8)
        grid[r, 64-w:64] = C['CLIFF_D'] if r > 40 else C['CLIFF_L']
        if w > 4: grid[r, 64-w:64-w+3] = C['CLIFF_M']
    # River in canyon bottom
    for r in range(48, 64):
        cw = 24 + int((r - 48) * 0.5)
        grid[r, cw:cw+6] = C['RIVER_L'] if (r % 2 == 0) else C['RIVER_D']
    # Saguaro on left ledge
    draw_line(grid, 34, 12, 42, 12, C['CACTUS'], 2)
    draw_line(grid, 37, 8, 37, 12, C['CACTUS'], 2)
    draw_line(grid, 35, 8, 37, 8, C['CACTUS'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 12. GEYSER BASIN (prod_nature_0012)
def draw_geyser_basin() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_BLU':   hex_to_rgba("#BAE6FD"),
        'SKY_LGT':   hex_to_rgba("#E0F2FE"),
        'STEAM_W':   hex_to_rgba("#FFFFFF"),
        'STEAM_S':   hex_to_rgba("#CBD5E1"),
        'STEAM_BLU': hex_to_rgba("#93C5FD"),
        'ROCK_D':    hex_to_rgba("#44403C"),
        'ROCK_M':    hex_to_rgba("#78716C"),
        'RING_ORG':  hex_to_rgba("#EA580C"),
        'RING_YEL':  hex_to_rgba("#FBBF24"),
        'POOL_TURQ': hex_to_rgba("#06B6D4"),
        'POOL_BLU':  hex_to_rgba("#0284C7"),
    }
    draw_rect(grid, 0, 0, 36, 63, C['SKY_BLU'])
    draw_rect(grid, 0, 0, 16, 63, C['SKY_LGT'])
    # Terraced earth
    draw_rect(grid, 36, 0, 63, 63, C['ROCK_M'])
    draw_rect(grid, 48, 0, 63, 63, C['ROCK_D'])
    # Thermal pool
    draw_ellipse(grid, 50, 32, 11, 26, C['RING_ORG'])
    draw_ellipse(grid, 50, 32, 9, 22, C['RING_YEL'])
    draw_ellipse(grid, 50, 32, 7, 17, C['POOL_TURQ'])
    draw_ellipse(grid, 50, 32, 4, 11, C['POOL_BLU'])
    # Geyser column eruption
    draw_ellipse(grid, 22, 32, 20, 7, C['STEAM_W'])
    draw_ellipse(grid, 18, 30, 14, 5, C['STEAM_BLU'])
    draw_circle(grid, 8, 32, 7, C['STEAM_W'])
    draw_circle(grid, 7, 28, 5, C['STEAM_S'])
    draw_circle(grid, 9, 36, 5, C['STEAM_W'])
    apply_outline(grid, C['OUT'])
    return grid

# 13. REDWOOD FOREST (prod_nature_0013)
def draw_redwood_forest() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'CANOPY_D':  hex_to_rgba("#14532D"),
        'CANOPY_M':  hex_to_rgba("#16A34A"),
        'CANOPY_L':  hex_to_rgba("#4ADE80"),
        'RAY_YEL':   hex_to_rgba("#FEF9C3"),
        'TRUNK_DK':  hex_to_rgba("#451A03"),
        'TRUNK_M':   hex_to_rgba("#78350F"),
        'TRUNK_L':   hex_to_rgba("#B45309"),
        'BARK_R':    hex_to_rgba("#9A3412"),
        'FERN_D':    hex_to_rgba("#065F46"),
        'FERN_L':    hex_to_rgba("#10B981"),
        'SOIL':      hex_to_rgba("#292524"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['CANOPY_D'])
    draw_ellipse(grid, 6, 20, 6, 18, C['CANOPY_M'])
    draw_ellipse(grid, 8, 46, 7, 16, C['CANOPY_L'])
    # Sunbeams filtering through
    for r in range(64):
        c1 = 16 + int(r * 0.3)
        c2 = 38 + int(r * 0.25)
        if 0 <= c1 < 64: grid[r, c1:c1+3] = C['RAY_YEL']
        if 0 <= c2 < 64: grid[r, c2:c2+3] = C['RAY_YEL']
    # Massive Redwood Trunks
    # Trunk 1
    draw_rect(grid, 12, 10, 60, 22, C['TRUNK_M'])
    grid[12:60, 10:13] = C['TRUNK_DK']
    grid[12:60, 18:22] = C['TRUNK_L']
    for r in range(16, 56, 4): grid[r, 14:17] = C['BARK_R']
    # Trunk 2
    draw_rect(grid, 8, 38, 60, 52, C['TRUNK_M'])
    grid[8:60, 38:41] = C['TRUNK_DK']
    grid[8:60, 48:52] = C['TRUNK_L']
    for r in range(12, 56, 5): grid[r, 43:46] = C['BARK_R']
    # Forest floor & ferns
    draw_rect(grid, 58, 0, 63, 63, C['SOIL'])
    for c in range(2, 62, 6):
        draw_line(grid, 58, c, 52, c-2, C['FERN_D'], 2)
        draw_line(grid, 58, c+2, 51, c+4, C['FERN_L'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 14. MANGROVE SWAMP (prod_nature_0014)
def draw_mangrove_swamp() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A14"),
        'SKY_MIST':  hex_to_rgba("#CCFBF1"),
        'CANOPY_D':  hex_to_rgba("#064E3B"),
        'CANOPY_M':  hex_to_rgba("#047857"),
        'CANOPY_L':  hex_to_rgba("#10B981"),
        'ROOT_DK':   hex_to_rgba("#3B2211"),
        'ROOT_M':    hex_to_rgba("#5C3A21"),
        'ROOT_L':    hex_to_rgba("#785031"),
        'WATER_D':   hex_to_rgba("#134E4A"),
        'WATER_M':   hex_to_rgba("#0D9488"),
        'WATER_REFL':hex_to_rgba("#14B8A6"),
        'LILY_PAD':  hex_to_rgba("#84CC16"),
    }
    draw_rect(grid, 0, 0, 30, 63, C['SKY_MIST'])
    # Lush mangrove canopy
    draw_ellipse(grid, 12, 32, 10, 28, C['CANOPY_D'])
    draw_ellipse(grid, 10, 24, 7, 16, C['CANOPY_M'])
    draw_ellipse(grid, 9, 42, 6, 14, C['CANOPY_L'])
    # Swamp water
    draw_rect(grid, 42, 0, 63, 63, C['WATER_D'])
    for r in range(46, 64, 4):
        grid[r, 10:54] = C['WATER_M']
        grid[r+1, 14:48] = C['WATER_REFL']
    # Arching stilt roots
    draw_line(grid, 22, 28, 48, 14, C['ROOT_DK'], 3)
    draw_line(grid, 22, 34, 48, 48, C['ROOT_DK'], 3)
    draw_line(grid, 24, 26, 46, 20, C['ROOT_M'], 2)
    draw_line(grid, 24, 36, 46, 40, C['ROOT_L'], 2)
    draw_line(grid, 28, 30, 48, 32, C['ROOT_M'], 2)
    # Lily pads
    draw_circle(grid, 54, 12, 3, C['LILY_PAD'])
    draw_circle(grid, 58, 52, 4, C['LILY_PAD'])
    apply_outline(grid, C['OUT'])
    return grid

# 15. GLACIER LAGOON (prod_nature_0015)
def draw_glacier_lagoon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_GRAY':  hex_to_rgba("#E2E8F0"),
        'SKY_BLU':   hex_to_rgba("#BAE6FD"),
        'ICE_WHT':   hex_to_rgba("#FFFFFF"),
        'ICE_L':     hex_to_rgba("#E0F2FE"),
        'ICE_M':     hex_to_rgba("#7DD3FC"),
        'ICE_CYAN':  hex_to_rgba("#0284C7"),
        'ICE_DK':    hex_to_rgba("#0369A1"),
        'WATER_NAVY':hex_to_rgba("#0C4A6E"),
        'WATER_MID': hex_to_rgba("#075985"),
        'WATER_SHIN':hex_to_rgba("#38BDF8"),
    }
    draw_rect(grid, 0, 0, 20, 63, C['SKY_GRAY'])
    grid[0:10, 0:64] = C['SKY_BLU']
    # Glacier wall
    draw_rect(grid, 18, 0, 38, 63, C['ICE_CYAN'])
    draw_rect(grid, 18, 0, 26, 63, C['ICE_L'])
    for r in range(20, 38):
        for c in range(0, 64, 6):
            grid[r, c:c+2] = C['ICE_WHT']
            grid[r, c+3:c+5] = C['ICE_DK']
    # Lagoon water
    draw_rect(grid, 38, 0, 63, 63, C['WATER_NAVY'])
    for r in range(40, 64, 3):
        grid[r, 6:58] = C['WATER_MID']
        grid[r, 12:44] = C['WATER_SHIN']
    # Floating icebergs
    draw_ellipse(grid, 46, 20, 4, 9, C['ICE_WHT'])
    grid[47:50, 16:24] = C['ICE_M']
    draw_ellipse(grid, 52, 46, 5, 11, C['ICE_WHT'])
    grid[53:57, 40:52] = C['ICE_CYAN']
    apply_outline(grid, C['OUT'])
    return grid

# 16. NORTHERN TUNDRA (prod_nature_0016)
def draw_northern_tundra() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_ICE':   hex_to_rgba("#F1F5F9"),
        'SKY_COLD':  hex_to_rgba("#CBD5E1"),
        'MTN_PURP':  hex_to_rgba("#6B7280"),
        'MTN_SNOW':  hex_to_rgba("#FFFFFF"),
        'TUNDRA_OLV':hex_to_rgba("#65A30D"),
        'TUNDRA_RUST':hex_to_rgba("#B45309"),
        'TUNDRA_YEL':hex_to_rgba("#EAB308"),
        'MOSS_DK':   hex_to_rgba("#3F6212"),
        'POND_ICE':  hex_to_rgba("#38BDF8"),
        'POND_DK':   hex_to_rgba("#0369A1"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_ICE'])
    draw_rect(grid, 0, 0, 12, 63, C['SKY_COLD'])
    # Distant mountain peaks
    for c in range(64):
        h = 10 + int(np.sin(c * 0.15) * 5)
        grid[24-h:24, c] = C['MTN_PURP']
        if h > 12: grid[24-h:24-h+3, c] = C['MTN_SNOW']
    # Tundra ground layers
    draw_rect(grid, 24, 0, 63, 63, C['TUNDRA_OLV'])
    for r in range(28, 64, 4):
        grid[r, 0:64] = C['TUNDRA_RUST'] if (r % 8 == 0) else C['TUNDRA_YEL']
    draw_rect(grid, 52, 0, 63, 63, C['MOSS_DK'])
    # Melt pond
    draw_ellipse(grid, 44, 36, 5, 14, C['POND_ICE'])
    draw_ellipse(grid, 45, 36, 3, 9, C['POND_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 17. SAND DUNES (prod_nature_0017)
def draw_sand_dunes() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#451A03"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'SUN_W':     hex_to_rgba("#FEF9C3"),
        'SAND_HI':   hex_to_rgba("#FDE68A"),
        'SAND_M':    hex_to_rgba("#F59E0B"),
        'SAND_D':    hex_to_rgba("#D97706"),
        'SHADOW_L':  hex_to_rgba("#B45309"),
        'SHADOW_D':  hex_to_rgba("#78350F"),
        'SHRUB':     hex_to_rgba("#4D7C0F"),
    }
    draw_rect(grid, 0, 0, 28, 63, C['SKY_AZURE'])
    grid[0:12, 0:64] = C['SKY_LGT']
    draw_circle(grid, 10, 48, 5, C['SUN_W'])
    # First dune (ridge line)
    for c in range(64):
        r_ridge = 26 + int(np.sin(c * 0.08) * 6)
        grid[r_ridge:44, c] = C['SAND_HI'] if c < 36 else C['SHADOW_L']
    # Second major dune
    for c in range(64):
        r_ridge = 38 + int(np.sin(c * 0.06 + 1.2) * 8)
        grid[r_ridge:56, c] = C['SAND_M'] if c > 28 else C['SHADOW_D']
    # Foreground dune
    for c in range(64):
        r_ridge = 50 + int(np.sin(c * 0.09 + 2.5) * 6)
        grid[r_ridge:64, c] = C['SAND_D'] if c < 42 else C['SHADOW_D']
    # Small desert bush
    draw_circle(grid, 54, 16, 3, C['SHRUB'])
    apply_outline(grid, C['OUT'])
    return grid

# 18. STARRY MILKY WAY (prod_nature_0018)
def draw_starry_milky_way() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'SKY_VOID':  hex_to_rgba("#090A1A"),
        'NEB_IND':   hex_to_rgba("#1E1B4B"),
        'NEB_PURP':  hex_to_rgba("#581C87"),
        'NEB_MAG':   hex_to_rgba("#9D174D"),
        'NEB_CYAN':  hex_to_rgba("#06B6D4"),
        'STAR_W':    hex_to_rgba("#FFFFFF"),
        'STAR_Y':    hex_to_rgba("#FEF08A"),
        'STAR_B':    hex_to_rgba("#93C5FD"),
        'MTN_SILH':  hex_to_rgba("#020617"),
        'PINE_SILH': hex_to_rgba("#05161A"),
    }
    grid[:, :] = C['SKY_VOID']
    # Swirling Milky Way band diagonally
    for r in range(64):
        center_c = int(r * 0.9)
        for c in range(center_c - 14, center_c + 15):
            if 0 <= c < 64:
                d = abs(c - center_c)
                if d < 4:    grid[r, c] = C['NEB_CYAN']
                elif d < 8:  grid[r, c] = C['NEB_MAG']
                elif d < 12: grid[r, c] = C['NEB_PURP']
                else:        grid[r, c] = C['NEB_IND']
    # Dense stars
    np.random.seed(42)
    for _ in range(70):
        rr = np.random.randint(0, 52)
        cc = np.random.randint(0, 64)
        col = C['STAR_W'] if _ % 3 == 0 else (C['STAR_Y'] if _ % 2 == 0 else C['STAR_B'])
        grid[rr, cc] = col
    # Dark mountain horizon silhouette
    for c in range(64):
        h = 8 + int(np.sin(c * 0.12) * 5)
        grid[64-h:64, c] = C['MTN_SILH']
    # Pine trees at bottom
    for c in range(4, 60, 8):
        draw_triangle(grid, (48, c), (63, c-4), (63, c+4), C['PINE_SILH'])
    apply_outline(grid, C['OUT'])
    return grid

# 19. ECLIPSE MOON (prod_nature_0019)
def draw_eclipse_moon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'SKY_NIGHT': hex_to_rgba("#090A1A"),
        'CORONA_W':  hex_to_rgba("#FFFFFF"),
        'CORONA_Y':  hex_to_rgba("#FEF08A"),
        'CORONA_O':  hex_to_rgba("#F97316"),
        'CORONA_R':  hex_to_rgba("#DC2626"),
        'MOON_DK':   hex_to_rgba("#18181B"),
        'MOON_BODY': hex_to_rgba("#0C0A09"),
        'STAR':      hex_to_rgba("#F8FAFC"),
        'GROUND_D':  hex_to_rgba("#1C1917"),
        'GROUND_M':  hex_to_rgba("#292524"),
    }
    grid[:, :] = C['SKY_NIGHT']
    # Corona glow rays
    draw_circle(grid, 26, 32, 22, C['CORONA_R'])
    draw_circle(grid, 26, 32, 18, C['CORONA_O'])
    draw_circle(grid, 26, 32, 14, C['CORONA_Y'])
    draw_circle(grid, 26, 32, 12, C['CORONA_W'])
    # Dark Moon disk obscuring Sun
    draw_circle(grid, 26, 32, 11, C['MOON_DK'])
    draw_circle(grid, 26, 32, 9, C['MOON_BODY'])
    # Diamond ring flash on top-right rim
    draw_circle(grid, 17, 39, 3, C['CORONA_W'])
    grid[17, 39] = C['CORONA_Y']
    # Background stars
    for (sr, sc) in [(8, 8), (12, 54), (6, 24), (38, 10), (36, 56)]:
        grid[sr, sc] = C['STAR']
    # Ground silhouette
    draw_rect(grid, 54, 0, 63, 63, C['GROUND_D'])
    draw_rect(grid, 58, 0, 63, 63, C['GROUND_M'])
    apply_outline(grid, C['OUT'])
    return grid

# 20. AURORA SKY (prod_nature_0020)
def draw_aurora_sky() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#030712"),
        'SKY_NAVY':  hex_to_rgba("#0B0F19"),
        'AURORA_G1': hex_to_rgba("#4ADE80"),
        'AURORA_G2': hex_to_rgba("#22C55E"),
        'AURORA_P1': hex_to_rgba("#C084FC"),
        'AURORA_P2': hex_to_rgba("#A855F7"),
        'STAR':      hex_to_rgba("#F8FAFC"),
        'SNOW_MTN':  hex_to_rgba("#E2E8F0"),
        'ICE_LAKE':  hex_to_rgba("#1E293B"),
        'ICE_REFL':  hex_to_rgba("#15803D"),
        'TREES':     hex_to_rgba("#022C22"),
    }
    grid[:, :] = C['SKY_NAVY']
    # Flowing aurora waves
    for c in range(64):
        r1 = 16 + int(np.sin(c * 0.12) * 8)
        r2 = 24 + int(np.sin(c * 0.14 + 1.0) * 7)
        grid[r1:r1+4, c] = C['AURORA_P1']
        grid[r1+4:r1+8, c] = C['AURORA_P2']
        grid[r2:r2+4, c] = C['AURORA_G1']
        grid[r2+4:r2+8, c] = C['AURORA_G2']
    # Stars
    for (sr, sc) in [(6, 12), (8, 48), (4, 30), (10, 58), (14, 4)]:
        grid[sr, sc] = C['STAR']
    # Mountain and frozen lake
    for c in range(64):
        h = 10 + int(np.sin(c * 0.1) * 6)
        grid[44-h:44, c] = C['SNOW_MTN']
    draw_rect(grid, 44, 0, 63, 63, C['ICE_LAKE'])
    grid[48:54, 12:52] = C['ICE_REFL']
    # Silhouette trees
    for c in range(2, 62, 7):
        draw_triangle(grid, (50, c), (63, c-3), (63, c+3), C['TREES'])
    apply_outline(grid, C['OUT'])
    return grid

# 21. CORAL ATOLL (prod_nature_0021)
def draw_coral_atoll() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'OCEAN_DK':  hex_to_rgba("#0284C7"),
        'OCEAN_MID': hex_to_rgba("#0EA5E9"),
        'REEF_TURQ': hex_to_rgba("#38BDF8"),
        'SURF_WHT':  hex_to_rgba("#FFFFFF"),
        'SAND_GLD':  hex_to_rgba("#FDE68A"),
        'CORAL_PNK': hex_to_rgba("#F43F5E"),
        'CORAL_PUR': hex_to_rgba("#A855F7"),
        'CORAL_YEL': hex_to_rgba("#FBBF24"),
        'LAGOON_SH': hex_to_rgba("#67E8F9"),
        'LAGOON_DP': hex_to_rgba("#06B6D4"),
    }
    grid[:, :] = C['OCEAN_DK']
    grid[10:54, 10:54] = C['OCEAN_MID']
    # Outer atoll reef ring
    draw_ring(grid, 32, 32, 24, 6, C['SURF_WHT'])
    draw_ring(grid, 32, 32, 22, 5, C['SAND_GLD'])
    # Coral garden spots
    draw_circle(grid, 22, 22, 4, C['CORAL_PNK'])
    draw_circle(grid, 42, 24, 4, C['CORAL_PUR'])
    draw_circle(grid, 34, 44, 4, C['CORAL_YEL'])
    # Inner sheltered turquoise lagoon
    draw_circle(grid, 32, 32, 14, C['LAGOON_SH'])
    draw_circle(grid, 32, 32, 8, C['LAGOON_DP'])
    apply_outline(grid, C['OUT'])
    return grid

# 22. MIST MOUNTAIN PEAK (prod_nature_0022)
def draw_mist_mountain_peak() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E293B"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'PEAK_SNOW': hex_to_rgba("#FFFFFF"),
        'PEAK_ROCK': hex_to_rgba("#475569"),
        'ROCK_SHAD': hex_to_rgba("#334155"),
        'MIST_WHT':  hex_to_rgba("#F8FAFC"),
        'MIST_LGT':  hex_to_rgba("#E2E8F0"),
        'MIST_SHAD': hex_to_rgba("#CBD5E1"),
        'PINE_DK':   hex_to_rgba("#0F172A"),
    }
    draw_rect(grid, 0, 0, 32, 63, C['SKY_AZURE'])
    grid[0:14, 0:64] = C['SKY_LGT']
    # Towering Mountain Peak
    draw_triangle(grid, (12, 32), (48, 10), (48, 54), C['ROCK_SHAD'])
    draw_triangle(grid, (12, 32), (48, 10), (48, 32), C['PEAK_ROCK'])
    draw_triangle(grid, (12, 32), (24, 24), (24, 40), C['PEAK_SNOW'])
    # Billowing Sea of Mist / Clouds
    draw_ellipse(grid, 42, 20, 8, 22, C['MIST_SHAD'])
    draw_ellipse(grid, 40, 20, 6, 18, C['MIST_LGT'])
    draw_ellipse(grid, 46, 44, 9, 20, C['MIST_SHAD'])
    draw_ellipse(grid, 44, 44, 7, 16, C['MIST_WHT'])
    draw_rect(grid, 52, 0, 63, 63, C['MIST_WHT'])
    # Pine peaks emerging through mist
    draw_triangle(grid, (48, 12), (58, 8), (58, 16), C['PINE_DK'])
    draw_triangle(grid, (50, 52), (60, 48), (60, 56), C['PINE_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 23. BAMBOO GROVE (prod_nature_0023)
def draw_bamboo_grove() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F281E"),
        'BG_MIST':   hex_to_rgba("#D1FAE5"),
        'BAMBOO_L':  hex_to_rgba("#86EFAC"),
        'BAMBOO_M':  hex_to_rgba("#22C55E"),
        'BAMBOO_D':  hex_to_rgba("#15803D"),
        'NODE_DK':   hex_to_rgba("#14532D"),
        'LEAF_L':    hex_to_rgba("#4ADE80"),
        'LEAF_D':    hex_to_rgba("#166534"),
        'STONE_LAN': hex_to_rgba("#64748B"),
        'STONE_LGT': hex_to_rgba("#94A3B8"),
        'GROUND_M':  hex_to_rgba("#064E3B"),
    }
    grid[:, :] = C['BG_MIST']
    # Bamboo stalks
    stalk_cols = [12, 26, 40, 52]
    for sc in stalk_cols:
        draw_rect(grid, 0, sc, 56, sc+4, C['BAMBOO_M'])
        grid[0:56, sc] = C['BAMBOO_D']
        grid[0:56, sc+3] = C['BAMBOO_L']
        for r in range(10, 56, 14):
            grid[r:r+2, sc-1:sc+5] = C['NODE_DK']
    # Bamboo leaves
    for (lr, lc) in [(14, 18), (28, 32), (18, 46), (36, 16), (42, 44)]:
        draw_line(grid, lr, lc, lr-6, lc+8, C['LEAF_L'], 2)
        draw_line(grid, lr, lc, lr-4, lc-6, C['LEAF_D'], 2)
    # Ground & Stone Lantern
    draw_rect(grid, 56, 0, 63, 63, C['GROUND_M'])
    draw_rect(grid, 44, 30, 56, 36, C['STONE_LAN'])
    draw_rect(grid, 42, 28, 44, 38, C['STONE_LGT'])
    apply_outline(grid, C['OUT'])
    return grid

# 24. FROZEN LAKE (prod_nature_0024)
def draw_frozen_lake() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_WINT':  hex_to_rgba("#E2E8F0"),
        'SKY_PALE':  hex_to_rgba("#F8FAFC"),
        'MTN_SLATE': hex_to_rgba("#475569"),
        'SNOW_WHT':  hex_to_rgba("#FFFFFF"),
        'ICE_CYAN':  hex_to_rgba("#7DD3FC"),
        'ICE_DEEP':  hex_to_rgba("#0284C7"),
        'CRACK_W':   hex_to_rgba("#F0F9FF"),
        'PINE_SNOW': hex_to_rgba("#1E293B"),
        'SHORE_DK':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_WINT'])
    grid[0:10, 0:64] = C['SKY_PALE']
    # Snow mountains
    for c in range(64):
        h = 12 + int(np.sin(c * 0.15) * 6)
        grid[24-h:24, c] = C['MTN_SLATE']
        if h > 14: grid[24-h:24-h+4, c] = C['SNOW_WHT']
    # Shoreline
    draw_rect(grid, 24, 0, 28, 63, C['SHORE_DK'])
    # Frozen ice sheet
    draw_rect(grid, 28, 0, 63, 63, C['ICE_DEEP'])
    grid[32:58, 4:60] = C['ICE_CYAN']
    # Cracks in ice
    draw_line(grid, 34, 16, 52, 38, C['CRACK_W'], 1)
    draw_line(grid, 42, 26, 48, 14, C['CRACK_W'], 1)
    draw_line(grid, 46, 32, 58, 48, C['CRACK_W'], 1)
    # Snow pine on shore
    draw_triangle(grid, (18, 12), (28, 6), (28, 18), C['PINE_SNOW'])
    grid[20:23, 11:14] = C['SNOW_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 25. AUTUMN CREEK (prod_nature_0025)
def draw_autumn_creek() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#291305"),
        'LEAF_RED':  hex_to_rgba("#DC2626"),
        'LEAF_ORG':  hex_to_rgba("#EA580C"),
        'LEAF_YEL':  hex_to_rgba("#FBBF24"),
        'LEAF_GLD':  hex_to_rgba("#D97706"),
        'TRUNK':     hex_to_rgba("#451A03"),
        'STONE_GRY': hex_to_rgba("#6B7280"),
        'STONE_LGT': hex_to_rgba("#9CA3AF"),
        'WATER_BLU': hex_to_rgba("#0284C7"),
        'WATER_LGT': hex_to_rgba("#38BDF8"),
        'WATER_FOAM':hex_to_rgba("#F0F9FF"),
    }
    # Autumn foliage canopy
    draw_rect(grid, 0, 0, 24, 63, C['LEAF_ORG'])
    draw_ellipse(grid, 10, 16, 8, 14, C['LEAF_RED'])
    draw_ellipse(grid, 8, 46, 7, 16, C['LEAF_YEL'])
    draw_line(grid, 12, 16, 26, 16, C['TRUNK'], 3)
    draw_line(grid, 10, 48, 26, 48, C['TRUNK'], 3)
    # Banks and stones
    draw_rect(grid, 24, 0, 63, 63, C['LEAF_GLD'])
    # Winding blue creek
    for r in range(24, 64):
        wc = 28 + int(np.sin(r * 0.15) * 8)
        grid[r, wc-6:wc+7] = C['WATER_BLU']
        grid[r, wc-2:wc+3] = C['WATER_LGT']
    # Stepping stones with foam
    draw_ellipse(grid, 38, 26, 3, 5, C['STONE_GRY'])
    grid[37, 25:28] = C['STONE_LGT']
    grid[41, 24:30] = C['WATER_FOAM']
    draw_ellipse(grid, 50, 34, 4, 6, C['STONE_GRY'])
    grid[49, 33:36] = C['STONE_LGT']
    grid[54, 32:38] = C['WATER_FOAM']
    apply_outline(grid, C['OUT'])
    return grid

# 26. DESERT CANYON (prod_nature_0026)
def draw_desert_canyon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#2A1208"),
        'SKY_AZURE': hex_to_rgba("#0284C7"),
        'SKY_LGT':   hex_to_rgba("#38BDF8"),
        'WALL_TERR': hex_to_rgba("#C2410C"),
        'WALL_OCHR': hex_to_rgba("#D97706"),
        'WALL_SHAD': hex_to_rgba("#7C2D12"),
        'WASH_SAND': hex_to_rgba("#FDE68A"),
        'WASH_PEB':  hex_to_rgba("#B45309"),
        'CACTUS_G':  hex_to_rgba("#15803D"),
        'CACTUS_L':  hex_to_rgba("#4ADE80"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_AZURE'])
    grid[0:10, 0:64] = C['SKY_LGT']
    # Left tiered canyon wall
    for r in range(16, 64):
        w = 16 + int((r - 16) * 0.5)
        grid[r, 0:w] = C['WALL_SHAD'] if (r % 6 < 3) else C['WALL_TERR']
    # Right sunny wall
    for r in range(12, 64):
        w = 18 + int((r - 12) * 0.6)
        grid[r, 64-w:64] = C['WALL_OCHR'] if (r % 8 < 4) else C['WALL_TERR']
    # Sandy dry riverbed wash
    for r in range(36, 64):
        grid[r, 20:44] = C['WASH_SAND']
        if r % 3 == 0: grid[r, 24:28] = C['WASH_PEB']
    # Saguaro cactus
    draw_line(grid, 44, 30, 56, 30, C['CACTUS_G'], 2)
    draw_line(grid, 48, 26, 48, 30, C['CACTUS_L'], 2)
    draw_line(grid, 46, 26, 48, 26, C['CACTUS_L'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 27. FLOATING ICEBERG (prod_nature_0027)
def draw_floating_iceberg() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_GRAY':  hex_to_rgba("#CBD5E1"),
        'SKY_PALE':  hex_to_rgba("#F1F5F9"),
        'ICE_SUN':   hex_to_rgba("#FFFFFF"),
        'ICE_SHAD':  hex_to_rgba("#93C5FD"),
        'WATER_LINE':hex_to_rgba("#38BDF8"),
        'DEEP_CYAN': hex_to_rgba("#0284C7"),
        'DEEP_NAVY': hex_to_rgba("#0C4A6E"),
        'ABYSS':     hex_to_rgba("#082F49"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_GRAY'])
    grid[0:12, 0:64] = C['SKY_PALE']
    # Deep underwater ocean
    draw_rect(grid, 24, 0, 63, 63, C['DEEP_NAVY'])
    draw_rect(grid, 48, 0, 63, 63, C['ABYSS'])
    # Waterline
    grid[24, 0:64] = C['WATER_LINE']
    # Iceberg tip above water
    draw_triangle(grid, (8, 30), (24, 18), (24, 44), C['ICE_SUN'])
    draw_triangle(grid, (8, 30), (24, 32), (24, 44), C['ICE_SHAD'])
    # Massive submerged iceberg body
    draw_polygon = draw_triangle
    draw_polygon(grid, (25, 14), (58, 28), (25, 52), C['DEEP_CYAN'])
    draw_triangle(grid, (25, 34), (58, 28), (25, 52), C['ICE_SHAD'])
    apply_outline(grid, C['OUT'])
    return grid

# 28. TROPICAL LAGOON (prod_nature_0028)
def draw_tropical_lagoon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0A192F"),
        'SKY_CYAN':  hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'CLOUD_W':   hex_to_rgba("#FFFFFF"),
        'WATER_AQUA':hex_to_rgba("#06B6D4"),
        'WATER_BLU': hex_to_rgba("#0284C7"),
        'SAND_WHT':  hex_to_rgba("#FEF3C7"),
        'SAND_GLD':  hex_to_rgba("#FDE68A"),
        'PALM_TRUNK':hex_to_rgba("#78350F"),
        'PALM_FROND':hex_to_rgba("#15803D"),
        'PALM_LGT':  hex_to_rgba("#4ADE80"),
    }
    draw_rect(grid, 0, 0, 30, 63, C['SKY_CYAN'])
    grid[0:12, 0:64] = C['SKY_LGT']
    draw_ellipse(grid, 8, 44, 4, 10, C['CLOUD_W'])
    # Crystal lagoon water
    draw_rect(grid, 30, 0, 63, 63, C['WATER_AQUA'])
    draw_rect(grid, 48, 0, 63, 63, C['WATER_BLU'])
    # Sandy beach crescent
    draw_ellipse(grid, 54, 16, 12, 22, C['SAND_GLD'])
    draw_ellipse(grid, 52, 14, 9, 18, C['SAND_WHT'])
    # Curved palm tree
    draw_line(grid, 48, 14, 18, 24, C['PALM_TRUNK'], 3)
    # Palm fronds
    draw_line(grid, 18, 24, 10, 14, C['PALM_FROND'], 2)
    draw_line(grid, 18, 24, 12, 34, C['PALM_LGT'], 2)
    draw_line(grid, 18, 24, 26, 36, C['PALM_FROND'], 2)
    draw_line(grid, 18, 24, 24, 12, C['PALM_LGT'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 29. STEAMING HOT SPRINGS (prod_nature_0029)
def draw_steaming_hot_springs() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_MIST':  hex_to_rgba("#E2E8F0"),
        'ROCK_VOLC': hex_to_rgba("#292524"),
        'ROCK_LGT':  hex_to_rgba("#57534E"),
        'TERRACE':   hex_to_rgba("#F59E0B"),
        'SPRING_TUR':hex_to_rgba("#06B6D4"),
        'SPRING_BLU':hex_to_rgba("#0284C7"),
        'STEAM_W':   hex_to_rgba("#FFFFFF"),
        'STEAM_S':   hex_to_rgba("#CBD5E1"),
        'MOSS':      hex_to_rgba("#4D7C0F"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_MIST'])
    # Dark volcanic rock formations
    draw_rect(grid, 24, 0, 63, 63, C['ROCK_VOLC'])
    for r in range(24, 64, 6): grid[r, 4:60] = C['ROCK_LGT']
    # Terraced hot springs pools
    draw_ellipse(grid, 34, 24, 6, 16, C['TERRACE'])
    draw_ellipse(grid, 34, 24, 4, 13, C['SPRING_TUR'])
    draw_ellipse(grid, 48, 40, 8, 20, C['TERRACE'])
    draw_ellipse(grid, 48, 40, 6, 17, C['SPRING_BLU'])
    # Rising curls of steam
    draw_line(grid, 30, 24, 16, 20, C['STEAM_W'], 2)
    draw_line(grid, 28, 28, 14, 30, C['STEAM_S'], 2)
    draw_line(grid, 42, 42, 22, 38, C['STEAM_W'], 2)
    # Moss accents
    draw_circle(grid, 28, 8, 3, C['MOSS'])
    draw_circle(grid, 42, 12, 3, C['MOSS'])
    apply_outline(grid, C['OUT'])
    return grid

# 30. SUNSET SAVANNAH (prod_nature_0030)
def draw_sunset_savannah() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'SKY_RED':   hex_to_rgba("#991B1B"),
        'SKY_ORG':   hex_to_rgba("#EA580C"),
        'SKY_AMB':   hex_to_rgba("#F59E0B"),
        'SKY_YEL':   hex_to_rgba("#FEF08A"),
        'SUN_CORE':  hex_to_rgba("#FFFFFF"),
        'MESA_D':    hex_to_rgba("#451A03"),
        'ACACIA':    hex_to_rgba("#18181B"),
        'GRASS_L':   hex_to_rgba("#CA8A04"),
        'GRASS_D':   hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 0, 0, 12, 63, C['SKY_RED'])
    draw_rect(grid, 12, 0, 24, 63, C['SKY_ORG'])
    draw_rect(grid, 24, 0, 36, 63, C['SKY_AMB'])
    draw_rect(grid, 36, 0, 46, 63, C['SKY_YEL'])
    draw_circle(grid, 28, 44, 8, C['SUN_CORE'])
    # Distant flat-topped mesa
    draw_rect(grid, 42, 6, 46, 32, C['MESA_D'])
    # Savannah ground
    draw_rect(grid, 46, 0, 63, 63, C['GRASS_D'])
    for c in range(2, 62, 5): draw_line(grid, 46, c, 42, c, C['GRASS_L'], 1)
    # Giant iconic Acacia tree silhouette
    draw_line(grid, 56, 20, 34, 22, C['ACACIA'], 3)
    draw_line(grid, 36, 22, 28, 12, C['ACACIA'], 2)
    draw_line(grid, 36, 22, 28, 32, C['ACACIA'], 2)
    # Flat canopy foliage umbrellas
    draw_ellipse(grid, 26, 12, 3, 10, C['ACACIA'])
    draw_ellipse(grid, 26, 32, 3, 12, C['ACACIA'])
    draw_ellipse(grid, 24, 22, 3, 14, C['ACACIA'])
    apply_outline(grid, C['OUT'])
    return grid

# 31. PINE VALLEY (prod_nature_0031)
def draw_pine_valley() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#E0F2FE"),
        'MTN_GRAN':  hex_to_rgba("#64748B"),
        'MTN_SNOW':  hex_to_rgba("#FFFFFF"),
        'PINE_DK':   hex_to_rgba("#064E3B"),
        'PINE_M':    hex_to_rgba("#047857"),
        'PINE_L':    hex_to_rgba("#10B981"),
        'RIVER_B':   hex_to_rgba("#0284C7"),
        'RIVER_W':   hex_to_rgba("#BAE6FD"),
    }
    draw_rect(grid, 0, 0, 22, 63, C['SKY_AZURE'])
    grid[0:10, 0:64] = C['SKY_LGT']
    # Twin granite peaks
    draw_triangle(grid, (8, 16), (28, 0), (28, 36), C['MTN_GRAN'])
    draw_triangle(grid, (8, 16), (16, 10), (16, 24), C['MTN_SNOW'])
    draw_triangle(grid, (6, 48), (28, 28), (28, 63), C['MTN_GRAN'])
    draw_triangle(grid, (6, 48), (14, 42), (14, 56), C['MTN_SNOW'])
    # Valley pine forest
    draw_rect(grid, 28, 0, 63, 63, C['PINE_DK'])
    for r in range(30, 58, 6):
        for c in range(2, 62, 8):
            draw_triangle(grid, (r, c), (r+7, c-3), (r+7, c+3), C['PINE_M'])
            grid[r+4:r+7, c] = C['PINE_L']
    # Winding valley river
    for r in range(28, 64):
        rc = 32 + int(np.sin(r * 0.18) * 6)
        grid[r, rc-3:rc+4] = C['RIVER_B']
        grid[r, rc] = C['RIVER_W']
    apply_outline(grid, C['OUT'])
    return grid

# 32. WAVE CREST (prod_nature_0032)
def draw_wave_crest() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#082F49"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'WAVE_ABYSS': hex_to_rgba("#0C4A6E"),
        'WAVE_DEEP': hex_to_rgba("#0284C7"),
        'WAVE_CYAN': hex_to_rgba("#06B6D4"),
        'WAVE_AQUA': hex_to_rgba("#22D3EE"),
        'FOAM_WHT':  hex_to_rgba("#FFFFFF"),
        'SPRAY':     hex_to_rgba("#F0F9FF"),
        'SAND_BED':  hex_to_rgba("#FDE68A"),
    }
    draw_rect(grid, 0, 0, 26, 63, C['SKY_AZURE'])
    grid[0:12, 0:64] = C['SKY_LGT']
    # Giant curling barrel wave
    draw_ellipse(grid, 38, 32, 18, 30, C['WAVE_ABYSS'])
    draw_ellipse(grid, 36, 30, 15, 26, C['WAVE_DEEP'])
    draw_ellipse(grid, 34, 28, 12, 22, C['WAVE_CYAN'])
    draw_ellipse(grid, 32, 26, 8, 16, C['WAVE_AQUA'])
    # Curling crest lip over the barrel
    draw_line(grid, 18, 48, 16, 28, C['FOAM_WHT'], 4)
    draw_line(grid, 16, 28, 24, 20, C['FOAM_WHT'], 3)
    # Spray particles
    for (sr, sc) in [(14, 24), (12, 32), (15, 42), (20, 16), (22, 14)]:
        grid[sr, sc] = C['SPRAY']
    # Sand bed underneath
    draw_rect(grid, 56, 0, 63, 63, C['SAND_BED'])
    apply_outline(grid, C['OUT'])
    return grid

# 33. BIOLUMINESCENT BAY (prod_nature_0033)
def draw_bioluminescent_bay() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'SKY_NIGHT': hex_to_rgba("#090A1A"),
        'STAR':      hex_to_rgba("#FFFFFF"),
        'WATER_DK':  hex_to_rgba("#030712"),
        'BIO_ELEC':  hex_to_rgba("#00F0FF"),
        'BIO_CYAN':  hex_to_rgba("#38BDF8"),
        'BIO_TEAL':  hex_to_rgba("#14B8A6"),
        'SHORE_DK':  hex_to_rgba("#1E293B"),
        'SAND_SLATE':hex_to_rgba("#334155"),
        'PALM_SILH': hex_to_rgba("#020617"),
    }
    grid[:, :] = C['SKY_NIGHT']
    for (sr, sc) in [(6, 10), (12, 32), (8, 54), (16, 44), (4, 22)]:
        grid[sr, sc] = C['STAR']
    # Dark ocean waters
    draw_rect(grid, 26, 0, 63, 63, C['WATER_DK'])
    # Glowing waves breaking
    for r in [32, 40, 48]:
        for c in range(8, 58):
            if (r + c) % 3 == 0: grid[r, c] = C['BIO_ELEC']
            elif (r + c) % 3 == 1: grid[r, c] = C['BIO_CYAN']
            else: grid[r, c] = C['BIO_TEAL']
    # Shoreline
    draw_rect(grid, 54, 0, 63, 63, C['SHORE_DK'])
    grid[58:64, 0:64] = C['SAND_SLATE']
    # Palm silhouette
    draw_line(grid, 58, 12, 30, 18, C['PALM_SILH'], 2)
    draw_ellipse(grid, 28, 18, 4, 10, C['PALM_SILH'])
    apply_outline(grid, C['OUT'])
    return grid

# 34. THUNDER PEAK (prod_nature_0034)
def draw_thunder_peak() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'STORM_DK':  hex_to_rgba("#18181B"),
        'STORM_M':   hex_to_rgba("#27272A"),
        'STORM_PUR': hex_to_rgba("#3B0764"),
        'BOLT_WHT':  hex_to_rgba("#FFFFFF"),
        'BOLT_YEL':  hex_to_rgba("#FEF08A"),
        'BOLT_GLOW': hex_to_rgba("#FACC15"),
        'PEAK_DK':   hex_to_rgba("#3F3F46"),
        'PEAK_LGT':  hex_to_rgba("#71717A"),
        'RAIN':      hex_to_rgba("#60A5FA"),
    }
    grid[:, :] = C['STORM_DK']
    draw_ellipse(grid, 16, 24, 12, 28, C['STORM_M'])
    draw_ellipse(grid, 18, 44, 10, 20, C['STORM_PUR'])
    # Jagged lightning bolt striking mountain
    draw_line(grid, 8, 34, 18, 30, C['BOLT_WHT'], 3)
    draw_line(grid, 18, 30, 24, 38, C['BOLT_YEL'], 3)
    draw_line(grid, 24, 38, 38, 32, C['BOLT_WHT'], 2)
    grid[8:38, 31:36] = np.where(grid[8:38, 31:36] == 0, C['BOLT_GLOW'], grid[8:38, 31:36])
    # Rugged mountain summit
    draw_triangle(grid, (38, 32), (63, 6), (63, 58), C['PEAK_DK'])
    draw_triangle(grid, (38, 32), (63, 6), (63, 32), C['PEAK_LGT'])
    # Rain streaks
    for r in range(24, 56, 4):
        for c in range(4, 60, 10):
            grid[r:r+2, c] = C['RAIN']
    apply_outline(grid, C['OUT'])
    return grid

# 35. OASIS SPRING (prod_nature_0035)
def draw_oasis_spring() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#451A03"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'DUNE_GLD':  hex_to_rgba("#FDE68A"),
        'DUNE_ORG':  hex_to_rgba("#F59E0B"),
        'DUNE_SHAD': hex_to_rgba("#D97706"),
        'SPRING_TUR':hex_to_rgba("#06B6D4"),
        'SPRING_BLU':hex_to_rgba("#0284C7"),
        'PALM_LEAF': hex_to_rgba("#15803D"),
        'PALM_LGT':  hex_to_rgba("#4ADE80"),
        'TRUNK':     hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 0, 0, 22, 63, C['SKY_AZURE'])
    grid[0:10, 0:64] = C['SKY_LGT']
    # Surrounding sand dunes
    draw_rect(grid, 22, 0, 63, 63, C['DUNE_ORG'])
    draw_ellipse(grid, 26, 20, 8, 24, C['DUNE_GLD'])
    draw_ellipse(grid, 28, 48, 8, 20, C['DUNE_SHAD'])
    # Blue oasis pool
    draw_ellipse(grid, 48, 32, 10, 22, C['SPRING_BLU'])
    draw_ellipse(grid, 48, 32, 7, 16, C['SPRING_TUR'])
    # Date palms around the water
    draw_line(grid, 46, 16, 24, 18, C['TRUNK'], 2)
    draw_circle(grid, 22, 18, 6, C['PALM_LEAF'])
    grid[20:24, 16:20] = C['PALM_LGT']
    draw_line(grid, 46, 46, 26, 44, C['TRUNK'], 2)
    draw_circle(grid, 24, 44, 6, C['PALM_LEAF'])
    grid[22:26, 42:46] = C['PALM_LGT']
    apply_outline(grid, C['OUT'])
    return grid

# 36. GRAND GORGE (prod_nature_0036)
def draw_grand_gorge() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'SKY_PALE':  hex_to_rgba("#FEF08A"),
        'SKY_CORAL': hex_to_rgba("#FB923C"),
        'LAYER_RED': hex_to_rgba("#B91C1C"),
        'LAYER_TER': hex_to_rgba("#C2410C"),
        'LAYER_OCH': hex_to_rgba("#D97706"),
        'LAYER_BRN': hex_to_rgba("#78350F"),
        'RIVER_EMR': hex_to_rgba("#059669"),
        'RIVER_LGT': hex_to_rgba("#34D399"),
        'SHRUB':     hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 20, 63, C['SKY_PALE'])
    draw_rect(grid, 12, 0, 20, 63, C['SKY_CORAL'])
    # Step-layered canyon walls
    for r in range(20, 64):
        w_left = 12 + int((r - 20) * 0.5)
        w_right = 14 + int((r - 20) * 0.55)
        col = C['LAYER_RED'] if (r % 8 < 2) else (C['LAYER_TER'] if (r % 8 < 4) else (C['LAYER_OCH'] if (r % 8 < 6) else C['LAYER_BRN']))
        grid[r, 0:w_left] = col
        grid[r, 64-w_right:64] = col
    # Emerald river carved at bottom
    for r in range(40, 64):
        rc = 30 + int(np.sin(r * 0.12) * 5)
        grid[r, rc-3:rc+4] = C['RIVER_EMR']
        grid[r, rc] = C['RIVER_LGT']
    draw_circle(grid, 32, 10, 2, C['SHRUB'])
    draw_circle(grid, 42, 54, 2, C['SHRUB'])
    apply_outline(grid, C['OUT'])
    return grid

# 37. CHERRY VALLEY (prod_nature_0037)
def draw_cherry_valley() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'SKY_LGT':   hex_to_rgba("#F0F9FF"),
        'HILL_LGT':  hex_to_rgba("#86EFAC"),
        'HILL_DK':   hex_to_rgba("#22C55E"),
        'SAKURA_DK': hex_to_rgba("#F43F5E"),
        'SAKURA_M':  hex_to_rgba("#FB7185"),
        'SAKURA_L':  hex_to_rgba("#FDA4AF"),
        'TRUNK':     hex_to_rgba("#451A03"),
        'PATH_STONE':hex_to_rgba("#E2E8F0"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_AZURE'])
    grid[0:10, 0:64] = C['SKY_LGT']
    # Rolling green hills
    draw_ellipse(grid, 34, 18, 14, 30, C['HILL_DK'])
    draw_ellipse(grid, 38, 48, 16, 32, C['HILL_LGT'])
    draw_rect(grid, 46, 0, 63, 63, C['HILL_DK'])
    # Winding stone path
    for r in range(40, 64):
        pc = 28 + int(np.sin(r * 0.14) * 6)
        grid[r, pc:pc+3] = C['PATH_STONE']
    # Blooming cherry trees
    for (tr, tc) in [(28, 16), (24, 46), (38, 10), (42, 52)]:
        draw_line(grid, tr+8, tc, tr+2, tc, C['TRUNK'], 2)
        draw_circle(grid, tr, tc, 7, C['SAKURA_DK'])
        draw_circle(grid, tr, tc, 5, C['SAKURA_M'])
        draw_circle(grid, tr-2, tc-2, 3, C['SAKURA_L'])
    apply_outline(grid, C['OUT'])
    return grid

# 38. MOSSY FOREST (prod_nature_0038)
def draw_mossy_forest() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#052E16"),
        'LIGHT_MIST':hex_to_rgba("#DCFCE7"),
        'MOSS_EMR':  hex_to_rgba("#22C55E"),
        'MOSS_LGT':  hex_to_rgba("#4ADE80"),
        'MOSS_DK':   hex_to_rgba("#15803D"),
        'BARK_DK':   hex_to_rgba("#3B2211"),
        'BARK_M':    hex_to_rgba("#5C3A21"),
        'FERN_FROND':hex_to_rgba("#166534"),
        'MUSH_RED':  hex_to_rgba("#EF4444"),
        'MUSH_WHT':  hex_to_rgba("#FFFFFF"),
    }
    grid[:, :] = C['LIGHT_MIST']
    # Twisted mossy tree trunks
    draw_line(grid, 6, 18, 56, 16, C['BARK_DK'], 6)
    grid[6:56, 18:22] = C['MOSS_EMR']
    grid[8:54, 19:21] = C['MOSS_LGT']
    draw_line(grid, 10, 46, 56, 44, C['BARK_M'], 6)
    grid[10:56, 44:48] = C['MOSS_DK']
    grid[12:54, 45:47] = C['MOSS_LGT']
    # Forest floor with ferns
    draw_rect(grid, 54, 0, 63, 63, C['MOSS_DK'])
    for c in range(2, 62, 7):
        draw_line(grid, 54, c, 46, c-3, C['FERN_FROND'], 2)
    # Red toadstool mushroom
    draw_ellipse(grid, 50, 32, 3, 5, C['MUSH_RED'])
    grid[49, 31] = C['MUSH_WHT']
    grid[49, 33] = C['MUSH_WHT']
    draw_rect(grid, 52, 31, 56, 33, C['MUSH_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 39. ALPINE MEADOW (prod_nature_0039)
def draw_alpine_meadow() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'PEAK_SNOW': hex_to_rgba("#FFFFFF"),
        'PEAK_SLATE':hex_to_rgba("#64748B"),
        'MEADOW_L':  hex_to_rgba("#86EFAC"),
        'MEADOW_M':  hex_to_rgba("#22C55E"),
        'FLWR_YEL':  hex_to_rgba("#FACC15"),
        'FLWR_RED':  hex_to_rgba("#F43F5E"),
        'FLWR_BLU':  hex_to_rgba("#60A5FA"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_AZURE'])
    grid[0:10, 0:64] = C['SKY_LGT']
    # Distant sharp alpine peaks
    draw_triangle(grid, (8, 20), (26, 4), (26, 38), C['PEAK_SLATE'])
    draw_triangle(grid, (8, 20), (16, 12), (16, 28), C['PEAK_SNOW'])
    draw_triangle(grid, (10, 48), (26, 34), (26, 62), C['PEAK_SLATE'])
    draw_triangle(grid, (10, 48), (18, 40), (18, 56), C['PEAK_SNOW'])
    # Rolling alpine meadow
    draw_rect(grid, 26, 0, 63, 63, C['MEADOW_M'])
    for r in range(30, 64, 4): grid[r, 0:64] = C['MEADOW_L'] if (r % 8 == 0) else C['MEADOW_M']
    # Dotting wildflowers
    np.random.seed(101)
    for _ in range(36):
        fr = np.random.randint(30, 62)
        fc = np.random.randint(2, 62)
        f_col = C['FLWR_YEL'] if _ % 3 == 0 else (C['FLWR_RED'] if _ % 2 == 0 else C['FLWR_BLU'])
        grid[fr, fc] = f_col
    apply_outline(grid, C['OUT'])
    return grid

# 40. VOLCANIC CRATER (prod_nature_0040)
def draw_volcanic_crater() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'SKY_ASH':   hex_to_rgba("#3F3F46"),
        'SKY_SMK':   hex_to_rgba("#71717A"),
        'SMOKE_LGT': hex_to_rgba("#A1A1AA"),
        'OBSIDIAN':  hex_to_rgba("#18181B"),
        'BASALT_M':  hex_to_rgba("#27272A"),
        'LAVA_RED':  hex_to_rgba("#DC2626"),
        'LAVA_ORG':  hex_to_rgba("#EA580C"),
        'LAVA_YEL':  hex_to_rgba("#FACC15"),
        'LAVA_WHT':  hex_to_rgba("#FEF08A"),
    }
    grid[:, :] = C['SKY_ASH']
    draw_ellipse(grid, 12, 32, 10, 24, C['SKY_SMK'])
    draw_ellipse(grid, 8, 30, 6, 16, C['SMOKE_LGT'])
    # Crater rim walls
    draw_rect(grid, 22, 0, 63, 63, C['OBSIDIAN'])
    draw_triangle(grid, (22, 10), (38, 0), (38, 22), C['BASALT_M'])
    draw_triangle(grid, (22, 54), (38, 42), (38, 63), C['BASALT_M'])
    # Bubbling molten lava caldera
    draw_ellipse(grid, 46, 32, 12, 26, C['LAVA_RED'])
    draw_ellipse(grid, 46, 32, 9, 20, C['LAVA_ORG'])
    draw_ellipse(grid, 46, 32, 6, 14, C['LAVA_YEL'])
    draw_circle(grid, 45, 30, 3, C['LAVA_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 41. SUNKEN SHIP ATOLL (prod_nature_0041)
def draw_sunken_ship_atoll() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#082F49"),
        'OCEAN_BLU': hex_to_rgba("#0284C7"),
        'LAGOON_AQU':hex_to_rgba("#38BDF8"),
        'SAND_GLD':  hex_to_rgba("#FDE68A"),
        'WOOD_DK':   hex_to_rgba("#451A03"),
        'WOOD_M':    hex_to_rgba("#78350F"),
        'MAST_LGT':  hex_to_rgba("#B45309"),
        'CORAL_PNK': hex_to_rgba("#F43F5E"),
        'CORAL_PUR': hex_to_rgba("#C084FC"),
        'SEAWEED':   hex_to_rgba("#15803D"),
    }
    grid[:, :] = C['OCEAN_BLU']
    # Sandy atoll shelf
    draw_circle(grid, 34, 32, 26, C['LAGOON_AQU'])
    draw_ring(grid, 34, 32, 24, 4, C['SAND_GLD'])
    # Sunken ship hull & ribs
    draw_ellipse(grid, 36, 32, 7, 16, C['WOOD_DK'])
    for c in range(20, 46, 5):
        draw_line(grid, 30, c, 42, c, C['WOOD_M'], 2)
    # Broken mast tilting upward
    draw_line(grid, 36, 32, 18, 42, C['MAST_LGT'], 2)
    # Coral colonies on wreck
    draw_circle(grid, 38, 22, 3, C['CORAL_PNK'])
    draw_circle(grid, 34, 40, 3, C['CORAL_PUR'])
    draw_line(grid, 40, 30, 48, 32, C['SEAWEED'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 42. MOONLIT COAST (prod_nature_0042)
def draw_moonlit_coast() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'SKY_INDIGO':hex_to_rgba("#0F172A"),
        'MOON_WHT':  hex_to_rgba("#F8FAFC"),
        'MOON_GLOW': hex_to_rgba("#94A3B8"),
        'STAR':      hex_to_rgba("#E2E8F0"),
        'OCEAN_DK':  hex_to_rgba("#0C152B"),
        'REFL_WHT':  hex_to_rgba("#FFFFFF"),
        'REFL_BLU':  hex_to_rgba("#38BDF8"),
        'CLIFF_DK':  hex_to_rgba("#1E293B"),
        'LIGHT_YEL': hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 28, 63, C['SKY_INDIGO'])
    draw_circle(grid, 12, 44, 6, C['MOON_GLOW'])
    draw_circle(grid, 12, 44, 4, C['MOON_WHT'])
    for (sr, sc) in [(6, 12), (18, 22), (8, 30), (14, 8)]: grid[sr, sc] = C['STAR']
    # Ocean surface
    draw_rect(grid, 28, 0, 63, 63, C['OCEAN_DK'])
    # Shimmering moonbeam reflection trail
    for r in range(28, 64):
        mc = 44 + int(np.sin(r * 0.2) * 2)
        grid[r, mc-2:mc+3] = C['REFL_BLU']
        grid[r, mc] = C['REFL_WHT']
    # Rocky sea cliffs & lighthouse on left
    for r in range(20, 64):
        w = 18 - int((r - 20) * 0.1)
        grid[r, 0:w] = C['CLIFF_DK']
    draw_rect(grid, 16, 6, 24, 10, C['MOON_WHT'])
    grid[17:19, 7:9] = C['LIGHT_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 43. DEEP SEA TRENCH (prod_nature_0043)
def draw_deep_sea_trench() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'ABYSS':     hex_to_rgba("#030712"),
        'CHIMNEY_DK':hex_to_rgba("#1C1917"),
        'CHIMNEY_M': hex_to_rgba("#44403C"),
        'VENT_GLOW': hex_to_rgba("#EA580C"),
        'VENT_CORE': hex_to_rgba("#FACC15"),
        'SMOKE_DK':  hex_to_rgba("#27272A"),
        'SMOKE_LGT': hex_to_rgba("#71717A"),
        'WORM_RED':  hex_to_rgba("#EF4444"),
        'WORM_WHT':  hex_to_rgba("#F8FAFC"),
    }
    grid[:, :] = C['ABYSS']
    # Hydrothermal chimney
    draw_rect(grid, 28, 26, 60, 38, C['CHIMNEY_DK'])
    grid[30:58, 28:32] = C['CHIMNEY_M']
    # Superheated glowing vent top
    draw_ellipse(grid, 28, 32, 3, 6, C['VENT_GLOW'])
    grid[28, 31:33] = C['VENT_CORE']
    # Billowing black smoker plume
    draw_ellipse(grid, 18, 32, 8, 12, C['SMOKE_DK'])
    draw_ellipse(grid, 10, 34, 7, 16, C['SMOKE_LGT'])
    # Giant tube worms at base
    draw_line(grid, 58, 20, 44, 22, C['WORM_WHT'], 2)
    grid[42:45, 22] = C['WORM_RED']
    draw_line(grid, 58, 44, 46, 42, C['WORM_WHT'], 2)
    grid[44:47, 42] = C['WORM_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 44. GOLDEN PRAIRIE (prod_nature_0044)
def draw_golden_prairie() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#3B2211"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_PALE':  hex_to_rgba("#BAE6FD"),
        'CLOUD_WHT': hex_to_rgba("#FFFFFF"),
        'WHEAT_GLD': hex_to_rgba("#FDE047"),
        'WHEAT_AMB': hex_to_rgba("#EAB308"),
        'WHEAT_BRN': hex_to_rgba("#B45309"),
        'FENCE_DK':  hex_to_rgba("#78350F"),
        'FENCE_LGT': hex_to_rgba("#9A3412"),
        'WINDMILL':  hex_to_rgba("#475569"),
    }
    draw_rect(grid, 0, 0, 26, 63, C['SKY_AZURE'])
    grid[0:12, 0:64] = C['SKY_PALE']
    draw_ellipse(grid, 10, 22, 5, 12, C['CLOUD_WHT'])
    # Distant rustic windmill
    draw_line(grid, 16, 50, 26, 50, C['WINDMILL'], 2)
    draw_circle(grid, 16, 50, 4, C['WINDMILL'])
    # Vast golden wheat fields
    draw_rect(grid, 26, 0, 63, 63, C['WHEAT_AMB'])
    for r in range(30, 64, 4): grid[r, 0:64] = C['WHEAT_GLD'] if (r % 8 == 0) else C['WHEAT_BRN']
    # Rustic split-rail wooden fence
    draw_line(grid, 48, 0, 56, 63, C['FENCE_DK'], 2)
    draw_line(grid, 42, 0, 50, 63, C['FENCE_DK'], 2)
    for c in [12, 28, 44, 60]: draw_line(grid, 40, c, 58, c, C['FENCE_LGT'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 45. CRYSTAL CAVE (prod_nature_0045)
def draw_crystal_cave() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'CAVE_VOID': hex_to_rgba("#0B0F19"),
        'ROCK_DK':   hex_to_rgba("#1E293B"),
        'ROCK_M':    hex_to_rgba("#334155"),
        'AMETH_PURP':hex_to_rgba("#9333EA"),
        'AMETH_LGT': hex_to_rgba("#C084FC"),
        'AMETH_WHT': hex_to_rgba("#F3E8FF"),
        'POOL_CYAN': hex_to_rgba("#06B6D4"),
        'POOL_REFL': hex_to_rgba("#A855F7"),
        'WATER_DK':  hex_to_rgba("#083344"),
    }
    grid[:, :] = C['CAVE_VOID']
    # Cavern rock ceilings and walls
    draw_triangle(grid, (0, 0), (18, 0), (0, 36), C['ROCK_DK'])
    draw_triangle(grid, (0, 63), (18, 63), (0, 28), C['ROCK_M'])
    # Subterranean crystal pool
    draw_rect(grid, 50, 0, 63, 63, C['WATER_DK'])
    grid[52:58, 8:56] = C['POOL_CYAN']
    grid[54:57, 18:46] = C['POOL_REFL']
    # Giant growing amethyst crystal clusters
    # Cluster 1 on floor
    draw_triangle(grid, (34, 18), (52, 12), (52, 24), C['AMETH_PURP'])
    grid[36:48, 16:19] = C['AMETH_LGT']
    grid[35:40, 17] = C['AMETH_WHT']
    # Cluster 2 on ceiling stalactite
    draw_triangle(grid, (28, 42), (8, 36), (8, 48), C['AMETH_PURP'])
    grid[12:26, 40:43] = C['AMETH_LGT']
    grid[22:27, 41] = C['AMETH_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 46. WINDY STEPPE (prod_nature_0046)
def draw_windy_steppe() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#60A5FA"),
        'SKY_PALE':  hex_to_rgba("#DBEAFE"),
        'WIND_STREK':hex_to_rgba("#FFFFFF"),
        'STEPPE_OLV':hex_to_rgba("#65A30D"),
        'STEPPE_GLD':hex_to_rgba("#EAB308"),
        'STEPPE_DK': hex_to_rgba("#4D7C0F"),
        'YURT_WHT':  hex_to_rgba("#F8FAFC"),
        'YURT_RED':  hex_to_rgba("#EF4444"),
        'YURT_DOOR': hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 0, 0, 28, 63, C['SKY_AZURE'])
    grid[0:12, 0:64] = C['SKY_PALE']
    # Wind streaks across sky
    draw_line(grid, 8, 4, 12, 40, C['WIND_STREK'], 1)
    draw_line(grid, 16, 20, 20, 60, C['WIND_STREK'], 1)
    # Vast steppe rolling plains
    draw_rect(grid, 28, 0, 63, 63, C['STEPPE_OLV'])
    for r in range(32, 64, 4): grid[r, 0:64] = C['STEPPE_GLD'] if (r % 8 == 0) else C['STEPPE_DK']
    # Traditional round yurt tent
    draw_rect(grid, 42, 38, 52, 54, C['YURT_WHT'])
    draw_triangle(grid, (36, 46), (42, 36), (42, 56), C['YURT_WHT'])
    grid[42, 36:57] = C['YURT_RED']
    draw_rect(grid, 46, 44, 52, 48, C['YURT_DOOR'])
    apply_outline(grid, C['OUT'])
    return grid

# 47. RAINFOREST CANOPY (prod_nature_0047)
def draw_rainforest_canopy() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'MIST_AQUA': hex_to_rgba("#CCFBF1"),
        'CANOPY_EMR':hex_to_rgba("#059669"),
        'CANOPY_LGT':hex_to_rgba("#34D399"),
        'CANOPY_DK': hex_to_rgba("#065F46"),
        'CANOPY_PAL':hex_to_rgba("#A7F3D0"),
        'TRUNK_VINE':hex_to_rgba("#451A03"),
        'PARROT_RED':hex_to_rgba("#EF4444"),
        'PARROT_BLU':hex_to_rgba("#3B82F6"),
        'PARROT_YEL':hex_to_rgba("#FACC15"),
    }
    grid[:, :] = C['MIST_AQUA']
    # Layered canopy domes
    draw_circle(grid, 38, 16, 18, C['CANOPY_DK'])
    draw_circle(grid, 34, 16, 14, C['CANOPY_EMR'])
    draw_circle(grid, 32, 16, 10, C['CANOPY_LGT'])
    draw_circle(grid, 42, 48, 20, C['CANOPY_DK'])
    draw_circle(grid, 38, 48, 16, C['CANOPY_EMR'])
    draw_circle(grid, 36, 48, 11, C['CANOPY_PAL'])
    # Emergent tree trunk
    draw_line(grid, 58, 32, 26, 32, C['TRUNK_VINE'], 3)
    # Scarlet macaw flying
    draw_triangle(grid, (18, 30), (22, 22), (22, 38), C['PARROT_RED'])
    grid[20:23, 24:28] = C['PARROT_BLU']
    grid[20:23, 32:36] = C['PARROT_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 48. SUNBURST CLOUDS (prod_nature_0048)
def draw_sunburst_clouds() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A30"),
        'SKY_AZURE': hex_to_rgba("#0284C7"),
        'SKY_LGT':   hex_to_rgba("#38BDF8"),
        'SUN_CORE':  hex_to_rgba("#FFFFFF"),
        'SUN_GLOW':  hex_to_rgba("#FEF08A"),
        'RAY_YEL':   hex_to_rgba("#FDE047"),
        'CLOUD_WHT': hex_to_rgba("#F8FAFC"),
        'CLOUD_SLT': hex_to_rgba("#94A3B8"),
        'HILL_DK':   hex_to_rgba("#15803D"),
        'HILL_LGT':  hex_to_rgba("#4ADE80"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['SKY_AZURE'])
    grid[0:16, 0:64] = C['SKY_LGT']
    # Sun behind clouds
    draw_circle(grid, 22, 32, 10, C['SUN_GLOW'])
    draw_circle(grid, 22, 32, 6, C['SUN_CORE'])
    # Dramatic crepuscular rays radiating downward
    for r in range(24, 52):
        c1 = 32 - int((r - 24) * 0.7)
        c2 = 32 + int((r - 24) * 0.7)
        c3 = 32 + int((r - 24) * 0.2)
        if 0 <= c1 < 64: grid[r, c1:c1+2] = C['RAY_YEL']
        if 0 <= c2 < 64: grid[r, c2:c2+2] = C['RAY_YEL']
        if 0 <= c3 < 64: grid[r, c3:c3+2] = C['RAY_YEL']
    # Towering cumulus clouds flanking sun
    draw_circle(grid, 24, 18, 12, C['CLOUD_SLT'])
    draw_circle(grid, 22, 18, 10, C['CLOUD_WHT'])
    draw_circle(grid, 24, 46, 12, C['CLOUD_SLT'])
    draw_circle(grid, 22, 46, 10, C['CLOUD_WHT'])
    # Rolling green hills at base
    draw_ellipse(grid, 54, 20, 10, 26, C['HILL_DK'])
    draw_ellipse(grid, 56, 44, 10, 28, C['HILL_LGT'])
    apply_outline(grid, C['OUT'])
    return grid

# 49. ZEN GARDEN (prod_nature_0049)
def draw_zen_garden() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'GRAVEL_PALE':hex_to_rgba("#F1F5F9"),
        'GRAVEL_M':  hex_to_rgba("#E2E8F0"),
        'GRAVEL_D':  hex_to_rgba("#CBD5E1"),
        'ROCK_DK':   hex_to_rgba("#334155"),
        'ROCK_M':    hex_to_rgba("#475569"),
        'MOSS_EMR':  hex_to_rgba("#22C55E"),
        'MOSS_DK':   hex_to_rgba("#15803D"),
        'MAPLE_RED': hex_to_rgba("#EF4444"),
        'BAMBOO_SPO':hex_to_rgba("#854D0E"),
    }
    grid[:, :] = C['GRAVEL_PALE']
    # Raked gravel lines
    for r in range(4, 64, 4):
        grid[r, 0:64] = C['GRAVEL_M']
        grid[r+1, 0:64] = C['GRAVEL_D']
    # Concentric raked ripples around main rock
    draw_ring(grid, 34, 32, 18, 2, C['GRAVEL_D'])
    draw_ring(grid, 34, 32, 14, 2, C['GRAVEL_M'])
    # Moss beds
    draw_ellipse(grid, 34, 32, 8, 12, C['MOSS_DK'])
    grid[32:36, 30:35] = C['MOSS_EMR']
    # Arranged dark zen boulders
    draw_circle(grid, 33, 31, 5, C['ROCK_DK'])
    grid[31:33, 29:32] = C['ROCK_M']
    draw_circle(grid, 44, 48, 4, C['ROCK_DK'])
    # Bamboo spout and red maple leaf
    draw_line(grid, 12, 10, 22, 14, C['BAMBOO_SPO'], 3)
    draw_circle(grid, 26, 46, 2, C['MAPLE_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 50. GEODE GROTTO (prod_nature_0050)
def draw_geode_grotto() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'CAVE_WALL': hex_to_rgba("#18181B"),
        'AGATE_BRN': hex_to_rgba("#78350F"),
        'AGATE_OCH': hex_to_rgba("#D97706"),
        'AGATE_WHT': hex_to_rgba("#FEF08A"),
        'AMETH_DK':  hex_to_rgba("#581C87"),
        'AMETH_M':   hex_to_rgba("#7E22CE"),
        'AMETH_L':   hex_to_rgba("#A855F7"),
        'AMETH_VIO': hex_to_rgba("#C084FC"),
        'CRYST_CORE':hex_to_rgba("#FFFFFF"),
    }
    grid[:, :] = C['CAVE_WALL']
    # Hollow geode shell rings
    draw_ellipse(grid, 32, 32, 24, 26, C['AGATE_BRN'])
    draw_ellipse(grid, 32, 32, 22, 24, C['AGATE_OCH'])
    draw_ellipse(grid, 32, 32, 20, 22, C['AGATE_WHT'])
    # Inner amethyst crystal cavern
    draw_ellipse(grid, 32, 32, 18, 20, C['AMETH_DK'])
    # Crystal prisms pointing inward from walls
    for ang in range(0, 360, 30):
        rad = np.radians(ang)
        r1 = int(32 + np.sin(rad) * 16)
        c1 = int(32 + np.cos(rad) * 18)
        r2 = int(32 + np.sin(rad) * 9)
        c2 = int(32 + np.cos(rad) * 10)
        draw_line(grid, r1, c1, r2, c2, C['AMETH_M'], 3)
        grid[r2, c2] = C['AMETH_VIO']
        if ang % 60 == 0: grid[r2, c2] = C['CRYST_CORE']
    apply_outline(grid, C['OUT'])
    return grid

NATURE_B2_ARTWORKS = [
    ("prod_nature_0011", "Canyon Sunrise",         "nature", draw_canyon_sunrise),
    ("prod_nature_0012", "Geyser Basin",           "nature", draw_geyser_basin),
    ("prod_nature_0013", "Redwood Forest",         "nature", draw_redwood_forest),
    ("prod_nature_0014", "Mangrove Swamp",         "nature", draw_mangrove_swamp),
    ("prod_nature_0015", "Glacier Lagoon",         "nature", draw_glacier_lagoon),
    ("prod_nature_0016", "Northern Tundra",        "nature", draw_northern_tundra),
    ("prod_nature_0017", "Sand Dunes",             "nature", draw_sand_dunes),
    ("prod_nature_0018", "Starry Milky Way",       "nature", draw_starry_milky_way),
    ("prod_nature_0019", "Eclipse Moon",           "nature", draw_eclipse_moon),
    ("prod_nature_0020", "Aurora Sky",             "nature", draw_aurora_sky),
    ("prod_nature_0021", "Coral Atoll",            "nature", draw_coral_atoll),
    ("prod_nature_0022", "Mist Mountain Peak",     "nature", draw_mist_mountain_peak),
    ("prod_nature_0023", "Bamboo Grove",           "nature", draw_bamboo_grove),
    ("prod_nature_0024", "Frozen Lake",            "nature", draw_frozen_lake),
    ("prod_nature_0025", "Autumn Creek",           "nature", draw_autumn_creek),
    ("prod_nature_0026", "Desert Canyon",          "nature", draw_desert_canyon),
    ("prod_nature_0027", "Floating Iceberg",       "nature", draw_floating_iceberg),
    ("prod_nature_0028", "Tropical Lagoon",        "nature", draw_tropical_lagoon),
    ("prod_nature_0029", "Steaming Hot Springs",   "nature", draw_steaming_hot_springs),
    ("prod_nature_0030", "Sunset Savannah",        "nature", draw_sunset_savannah),
    ("prod_nature_0031", "Pine Valley",            "nature", draw_pine_valley),
    ("prod_nature_0032", "Wave Crest",             "nature", draw_wave_crest),
    ("prod_nature_0033", "Bioluminescent Bay",     "nature", draw_bioluminescent_bay),
    ("prod_nature_0034", "Thunder Peak",           "nature", draw_thunder_peak),
    ("prod_nature_0035", "Oasis Spring",           "nature", draw_oasis_spring),
    ("prod_nature_0036", "Grand Gorge",            "nature", draw_grand_gorge),
    ("prod_nature_0037", "Cherry Valley",          "nature", draw_cherry_valley),
    ("prod_nature_0038", "Mossy Forest",           "nature", draw_mossy_forest),
    ("prod_nature_0039", "Alpine Meadow",          "nature", draw_alpine_meadow),
    ("prod_nature_0040", "Volcanic Crater",        "nature", draw_volcanic_crater),
    ("prod_nature_0041", "Sunken Ship Atoll",      "nature", draw_sunken_ship_atoll),
    ("prod_nature_0042", "Moonlit Coast",          "nature", draw_moonlit_coast),
    ("prod_nature_0043", "Deep Sea Trench",        "nature", draw_deep_sea_trench),
    ("prod_nature_0044", "Golden Prairie",         "nature", draw_golden_prairie),
    ("prod_nature_0045", "Crystal Cave",           "nature", draw_crystal_cave),
    ("prod_nature_0046", "Windy Steppe",           "nature", draw_windy_steppe),
    ("prod_nature_0047", "Rainforest Canopy",      "nature", draw_rainforest_canopy),
    ("prod_nature_0048", "Sunburst Clouds",        "nature", draw_sunburst_clouds),
    ("prod_nature_0049", "Zen Garden",             "nature", draw_zen_garden),
    ("prod_nature_0050", "Geode Grotto",           "nature", draw_geode_grotto),
]
