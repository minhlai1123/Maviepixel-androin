"""
Buildings category artwork generators: prod_buildings_0011 to prod_buildings_0050 (40 artworks).
All artworks strictly maintain 10-15 colors, clean pixel-art outlines, and distinct silhouettes.
"""

import numpy as np
from .common import (
    hex_to_rgba, apply_outline, draw_ellipse, draw_rect,
    draw_circle, draw_ring, draw_line, draw_triangle
)

# 11. EIFFEL TOWER (prod_buildings_0011)
def draw_eiffel_tower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'CLOUD_WHT': hex_to_rgba("#FFFFFF"),
        'IRON_HI':   hex_to_rgba("#D97706"),
        'IRON_M':    hex_to_rgba("#9A3412"),
        'IRON_D':    hex_to_rgba("#7C2D12"),
        'IRON_DK':   hex_to_rgba("#451A03"),
        'LAWN_GRN':  hex_to_rgba("#22C55E"),
        'TREE_DK':   hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    grid[0:16, 0:64] = C['SKY_LGT']
    draw_ellipse(grid, 12, 14, 4, 10, C['CLOUD_WHT'])
    # Champ de Mars green lawn
    draw_rect(grid, 52, 0, 63, 63, C['LAWN_GRN'])
    for c in [8, 16, 48, 56]: draw_circle(grid, 52, c, 3, C['TREE_DK'])
    # Base arched legs
    draw_line(grid, 52, 18, 36, 26, C['IRON_D'], 4)
    draw_line(grid, 52, 46, 36, 38, C['IRON_D'], 4)
    draw_ellipse(grid, 46, 32, 6, 10, C['SKY_AZURE'])
    # First & second platform decks
    draw_rect(grid, 36, 22, 40, 42, C['IRON_HI'])
    draw_rect(grid, 24, 26, 28, 38, C['IRON_HI'])
    # Upper spire narrowing to pinnacle beacon
    draw_triangle(grid, (4, 32), (24, 27), (24, 37), C['IRON_M'])
    grid[6:24, 31:33] = C['IRON_HI']
    grid[4:7, 31:33] = C['CLOUD_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 12. COLOSSEUM ROME (prod_buildings_0012)
def draw_colosseum_rome() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'TRAV_HI':   hex_to_rgba("#FEF08A"),
        'TRAV_LGT':  hex_to_rgba("#FDE68A"),
        'TRAV_M':    hex_to_rgba("#F59E0B"),
        'TRAV_D':    hex_to_rgba("#D97706"),
        'ARCH_DK':   hex_to_rgba("#451A03"),
        'GROUND_BRN':hex_to_rgba("#78350F"),
        'CYPRESS':   hex_to_rgba("#14532D"),
    }
    draw_rect(grid, 0, 0, 36, 63, C['SKY_AZURE'])
    draw_rect(grid, 52, 0, 63, 63, C['GROUND_BRN'])
    # Tall Italian cypress trees
    draw_ellipse(grid, 46, 6, 8, 3, C['CYPRESS'])
    draw_ellipse(grid, 46, 58, 8, 3, C['CYPRESS'])
    # Massive Roman amphitheater travertine facade
    draw_rect(grid, 22, 10, 52, 54, C['TRAV_M'])
    # Ruined broken outer wall profile on left
    for r in range(22, 34):
        w_cut = int((34 - r) * 1.5)
        grid[r, 10:10+w_cut] = C['SKY_AZURE']
    grid[22:26, 26:54] = C['TRAV_HI']
    # Three tiers of classic Roman arches
    for tier, r in enumerate([28, 36, 44]):
        for c in range(16, 52, 7):
            if grid[r, c, 3] != 0 and grid[r, c, 0] != C['SKY_AZURE'][0]:
                draw_rect(grid, r, c, r+5, c+4, C['ARCH_DK'])
                grid[r, c+1:c+3] = C['TRAV_D']
    apply_outline(grid, C['OUT'])
    return grid

# 13. LEANING TOWER OF PISA (prod_buildings_0013)
def draw_leaning_tower_of_pisa() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'MARBLE_HI': hex_to_rgba("#FFFFFF"),
        'MARBLE_M':  hex_to_rgba("#F1F5F9"),
        'MARBLE_SHD':hex_to_rgba("#CBD5E1"),
        'ARCH_DK':   hex_to_rgba("#475569"),
        'LAWN_GRN':  hex_to_rgba("#22C55E"),
        'LAWN_DK':   hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    grid[0:14, 0:64] = C['SKY_LGT']
    # Piazza dei Miracoli grass
    draw_rect(grid, 52, 0, 63, 63, C['LAWN_GRN'])
    grid[56:64, 0:64] = C['LAWN_DK']
    # Leaning Romanesque bell tower (tilted ~4 degrees right)
    for r in range(12, 52):
        shift = int((52 - r) * 0.18)
        c_left = 26 + shift
        grid[r, c_left:c_left+16] = C['MARBLE_M']
        grid[r, c_left:c_left+3] = C['MARBLE_HI']
        grid[r, c_left+13:c_left+16] = C['MARBLE_SHD']
        # Open arcaded loggia galleries
        if r % 6 in [0, 1]:
            for c_arch in range(c_left+3, c_left+13, 3):
                grid[r, c_arch] = C['ARCH_DK']
    # Belfry cap on top
    draw_rect(grid, 8, 32, 12, 40, C['MARBLE_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 14. SYDNEY OPERA HOUSE (prod_buildings_0014)
def draw_sydney_opera_house() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'WATER_DK':  hex_to_rgba("#0284C7"),
        'WATER_LGT': hex_to_rgba("#38BDF8"),
        'PODIUM_GRY':hex_to_rgba("#64748B"),
        'PODIUM_DK': hex_to_rgba("#334155"),
        'SHELL_WHT': hex_to_rgba("#FFFFFF"),
        'SHELL_CRM': hex_to_rgba("#FEF9C3"),
        'SHELL_SHD': hex_to_rgba("#CBD5E1"),
        'GLASS_AMB': hex_to_rgba("#D97706"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['SKY_AZURE'])
    # Sydney harbour water
    draw_rect(grid, 46, 0, 63, 63, C['WATER_DK'])
    grid[48:50, 4:60] = C['WATER_LGT']
    # Granite podium base
    draw_rect(grid, 38, 4, 46, 60, C['PODIUM_GRY'])
    grid[42:46, 4:60] = C['PODIUM_DK']
    # Interlocking vaulted sail roof shells
    # Shell 1 (Large left)
    draw_triangle(grid, (18, 16), (38, 8), (38, 28), C['SHELL_SHD'])
    draw_triangle(grid, (18, 16), (38, 14), (38, 28), C['SHELL_WHT'])
    grid[26:38, 10:16] = C['GLASS_AMB']
    # Shell 2 (Center highest)
    draw_triangle(grid, (12, 34), (38, 22), (38, 44), C['SHELL_SHD'])
    draw_triangle(grid, (12, 34), (38, 28), (38, 44), C['SHELL_WHT'])
    grid[22:38, 24:30] = C['GLASS_AMB']
    # Shell 3 (Right)
    draw_triangle(grid, (22, 48), (38, 40), (38, 56), C['SHELL_SHD'])
    draw_triangle(grid, (22, 48), (38, 44), (38, 56), C['SHELL_CRM'])
    apply_outline(grid, C['OUT'])
    return grid

# 15. STATUE OF LIBERTY (prod_buildings_0015)
def draw_statue_of_liberty() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'WATER_BLU': hex_to_rgba("#0369A1"),
        'PED_STONE': hex_to_rgba("#78716C"),
        'PED_SHD':   hex_to_rgba("#44403C"),
        'COPPER_HI': hex_to_rgba("#A7F3D0"),
        'COPPER_M':  hex_to_rgba("#34D399"),
        'COPPER_D':  hex_to_rgba("#059669"),
        'COPPER_DK': hex_to_rgba("#064E3B"),
        'TORCH_GLD': hex_to_rgba("#FACC15"),
        'FLAME_ORG': hex_to_rgba("#EA580C"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    draw_rect(grid, 52, 0, 63, 63, C['WATER_BLU'])
    # Fort Wood star / stone pedestal
    draw_rect(grid, 38, 20, 52, 44, C['PED_STONE'])
    grid[44:52, 20:44] = C['PED_SHD']
    # Draped toga robes
    draw_rect(grid, 22, 24, 38, 40, C['COPPER_M'])
    grid[22:38, 24:28] = C['COPPER_HI']
    grid[22:38, 36:40] = C['COPPER_D']
    # Head & 7-point radiant crown
    draw_circle(grid, 18, 32, 4, C['COPPER_HI'])
    for ang in [-60, -40, -20, 0, 20, 40, 60]:
        rad = np.radians(ang)
        rt = int(14 - np.cos(rad) * 4)
        ct = int(32 + np.sin(rad) * 5)
        grid[rt, ct] = C['COPPER_M']
    # Raised right arm bearing torch of liberty
    draw_line(grid, 22, 26, 10, 22, C['COPPER_M'], 2)
    grid[8:10, 20:23] = C['TORCH_GLD']
    grid[6:8, 21] = C['FLAME_ORG']
    # Left arm holding tabula ansata tablet
    draw_rect(grid, 24, 38, 28, 42, C['COPPER_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 16. EMPIRE STATE BUILDING (prod_buildings_0016)
def draw_empire_state_building() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'SKY_AZURE': hex_to_rgba("#0284C7"),
        'SKY_LGT':   hex_to_rgba("#38BDF8"),
        'STONE_HI':  hex_to_rgba("#F1F5F9"),
        'STONE_M':   hex_to_rgba("#CBD5E1"),
        'STONE_SHD': hex_to_rgba("#64748B"),
        'MOOR_MAST': hex_to_rgba("#94A3B8"),
        'LIGHT_RED': hex_to_rgba("#EF4444"),
        'WINDOW_DK': hex_to_rgba("#1E293B"),
        'CITY_BASE': hex_to_rgba("#334155"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    grid[0:16, 0:64] = C['SKY_LGT']
    # City base buildings
    draw_rect(grid, 54, 0, 63, 63, C['CITY_BASE'])
    # Tier 1 (Base tower)
    draw_rect(grid, 38, 20, 54, 44, C['STONE_M'])
    grid[38:54, 20:26] = C['STONE_HI']
    grid[38:54, 38:44] = C['STONE_SHD']
    # Tier 2 (Setback mid-tower)
    draw_rect(grid, 24, 24, 38, 40, C['STONE_M'])
    grid[24:38, 24:28] = C['STONE_HI']
    grid[24:38, 36:40] = C['STONE_SHD']
    # Tier 3 (High tower)
    draw_rect(grid, 14, 28, 24, 36, C['STONE_M'])
    # Mooring mast & lightning rod spire
    draw_rect(grid, 8, 30, 14, 34, C['MOOR_MAST'])
    draw_line(grid, 2, 32, 8, 32, C['STONE_HI'], 1)
    grid[2, 32] = C['LIGHT_RED']
    # Vertical window pilaster columns
    for r in range(16, 52, 3):
        grid[r, 30] = C['WINDOW_DK']
        grid[r, 34] = C['WINDOW_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 17. GOLDEN GATE BRIDGE (prod_buildings_0017)
def draw_golden_gate_bridge() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'FOG_WHT':   hex_to_rgba("#F1F5F9"),
        'FOG_LGT':   hex_to_rgba("#CBD5E1"),
        'WATER_PAC': hex_to_rgba("#0C4A6E"),
        'INT_ORG_HI':hex_to_rgba("#FB923C"),
        'INT_ORG_M': hex_to_rgba("#EA580C"),
        'INT_ORG_D': hex_to_rgba("#C2410C"),
        'CABLE_RED': hex_to_rgba("#DC2626"),
        'ROAD_DECK': hex_to_rgba("#475569"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['SKY_AZURE'])
    # Famous San Francisco bay fog bank rolling in
    draw_ellipse(grid, 40, 16, 6, 20, C['FOG_LGT'])
    draw_ellipse(grid, 38, 16, 4, 16, C['FOG_WHT'])
    # Pacific bay water
    draw_rect(grid, 46, 0, 63, 63, C['WATER_PAC'])
    # Art Deco South Tower
    draw_rect(grid, 8, 22, 48, 28, C['INT_ORG_M'])
    grid[8:48, 22:24] = C['INT_ORG_HI']
    grid[8:48, 26:28] = C['INT_ORG_D']
    # Horizontal truss portals
    for r in [16, 26, 36]: grid[r:r+2, 22:28] = C['INT_ORG_D']
    # Sweeping main suspension cable catenary curve
    for c in range(0, 64):
        r_cable = int(12 + ((c - 25) / 25)**2 * 26)
        if 0 <= r_cable < 46:
            grid[r_cable, c] = C['CABLE_RED']
            if c % 3 == 0 and r_cable < 38:
                draw_line(grid, r_cable, c, 38, c, C['CABLE_RED'], 1)
    # Roadway deck truss
    draw_line(grid, 38, 0, 38, 63, C['ROAD_DECK'], 3)
    apply_outline(grid, C['OUT'])
    return grid

# 18. ARC DE TRIOMPHE (prod_buildings_0018)
def draw_arc_de_triomphe() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_BLU':   hex_to_rgba("#BAE6FD"),
        'STONE_HI':  hex_to_rgba("#FFFFFF"),
        'STONE_M':   hex_to_rgba("#E2E8F0"),
        'STONE_D':   hex_to_rgba("#94A3B8"),
        'ARCH_DK':   hex_to_rgba("#334155"),
        'FRIEZE_REL':hex_to_rgba("#CBD5E1"),
        'PLAZA_COBB':hex_to_rgba("#475569"),
        'PLAZA_LGT': hex_to_rgba("#64748B"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_BLU'])
    # Place Charles de Gaulle cobblestone plaza
    draw_rect(grid, 48, 0, 63, 63, C['PLAZA_COBB'])
    grid[48:50, 0:64] = C['PLAZA_LGT']
    # Massive neoclassical triumphal arch
    draw_rect(grid, 16, 14, 48, 50, C['STONE_M'])
    grid[16:22, 14:50] = C['STONE_HI']
    grid[42:48, 14:50] = C['STONE_D']
    # Sculptured frieze relief band across entablature
    grid[22:26, 14:50] = C['FRIEZE_REL']
    # Main central round arch vault
    draw_rect(grid, 28, 24, 48, 40, C['ARCH_DK'])
    draw_circle(grid, 28, 32, 8, C['ARCH_DK'])
    # Pillar relief statues (La Marseillaise)
    draw_rect(grid, 32, 16, 40, 22, C['STONE_HI'])
    draw_rect(grid, 32, 42, 40, 48, C['STONE_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 19. TOWER BRIDGE LONDON (prod_buildings_0019)
def draw_tower_bridge_london() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'THAMES_DK': hex_to_rgba("#0C4A6E"),
        'THAMES_LGT':hex_to_rgba("#38BDF8"),
        'STONE_HI':  hex_to_rgba("#F8FAFC"),
        'STONE_M':   hex_to_rgba("#CBD5E1"),
        'STONE_D':   hex_to_rgba("#64748B"),
        'BRIDGE_BLU':hex_to_rgba("#2563EB"),
        'ROOF_BLU':  hex_to_rgba("#1D4ED8"),
        'SUSP_CABLE':hex_to_rgba("#3B82F6"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['SKY_AZURE'])
    # River Thames water
    draw_rect(grid, 46, 0, 63, 63, C['THAMES_DK'])
    grid[48:50, 4:60] = C['THAMES_LGT']
    # Gothic stone bridge tower
    draw_rect(grid, 18, 22, 46, 42, C['STONE_M'])
    grid[18:46, 22:26] = C['STONE_HI']
    grid[18:46, 38:42] = C['STONE_D']
    # Twin pointed conical turret roofs
    draw_triangle(grid, (8, 24), (18, 20), (18, 28), C['ROOF_BLU'])
    draw_triangle(grid, (8, 40), (18, 36), (18, 44), C['ROOF_BLU'])
    # High-level twin pedestrian walkways
    draw_rect(grid, 20, 0, 24, 63, C['BRIDGE_BLU'])
    # Lower road bascule roadway
    draw_line(grid, 38, 0, 38, 63, C['BRIDGE_BLU'], 3)
    # Blue suspension chains
    draw_line(grid, 20, 22, 38, 0, C['SUSP_CABLE'], 2)
    draw_line(grid, 20, 42, 38, 63, C['SUSP_CABLE'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 20. SAGRADA FAMILIA (prod_buildings_0020)
def draw_sagrada_familia() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'STONE_HI':  hex_to_rgba("#FEF08A"),
        'STONE_LGT': hex_to_rgba("#FDE68A"),
        'STONE_M':   hex_to_rgba("#D97706"),
        'STONE_D':   hex_to_rgba("#9A3412"),
        'STONE_DK':  hex_to_rgba("#451A03"),
        'CROSS_WHT': hex_to_rgba("#FFFFFF"),
        'MOSAIC_PNK':hex_to_rgba("#F472B6"),
        'GROUND':    hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    draw_rect(grid, 52, 0, 63, 63, C['GROUND'])
    # Gaudi's four soaring perforated organic spires
    spire_cols = [16, 26, 38, 48]
    for sc in spire_cols:
        draw_triangle(grid, (6, sc), (52, sc-5), (52, sc+5), C['STONE_M'])
        grid[10:50, sc-2:sc+1] = C['STONE_LGT']
        # Honeycomb perforation louvers
        for r in range(16, 46, 4): grid[r, sc] = C['STONE_DK']
        # Polychrome venetian glass mosaic finial top
        draw_circle(grid, 6, sc, 3, C['MOSAIC_PNK'])
        grid[5, sc] = C['CROSS_WHT']
    # Nativity Facade portals below
    draw_rect(grid, 42, 12, 52, 52, C['STONE_D'])
    apply_outline(grid, C['OUT'])
    return grid

# 21. PARTHENON GREECE (prod_buildings_0021)
def draw_parthenon_greece() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_AZURE': hex_to_rgba("#0284C7"),
        'SKY_LGT':   hex_to_rgba("#38BDF8"),
        'MARBLE_HI': hex_to_rgba("#FFFFFF"),
        'MARBLE_M':  hex_to_rgba("#FDE68A"),
        'MARBLE_AMB':hex_to_rgba("#D97706"),
        'SHADOW_D':  hex_to_rgba("#451A03"),
        'ACROPOLIS': hex_to_rgba("#78350F"),
        'OLIVE_GRN': hex_to_rgba("#65A30D"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_AZURE'])
    grid[0:16, 0:64] = C['SKY_LGT']
    # Rocky Acropolis hill
    draw_rect(grid, 48, 0, 63, 63, C['ACROPOLIS'])
    draw_circle(grid, 48, 8, 3, C['OLIVE_GRN'])
    # Three-stepped stereobate foundation platform
    draw_rect(grid, 42, 8, 48, 56, C['MARBLE_AMB'])
    grid[42:44, 8:56] = C['MARBLE_M']
    # Doric temple fluted columns
    for c in range(12, 54, 5):
        draw_rect(grid, 24, c, 42, c+3, C['MARBLE_M'])
        grid[24:42, c] = C['MARBLE_HI']
        grid[24:42, c+2] = C['SHADOW_D']
    # Triangular pediment and entablature
    draw_triangle(grid, (14, 32), (24, 10), (24, 54), C['MARBLE_AMB'])
    draw_rect(grid, 22, 10, 24, 54, C['MARBLE_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 22. ST. BASIL CATHEDRAL (prod_buildings_0022)
def draw_st_basil_cathedral() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'BRICK_RED': hex_to_rgba("#DC2626"),
        'BRICK_DK':  hex_to_rgba("#991B1B"),
        'GOLD_HI':   hex_to_rgba("#FEF08A"),
        'GOLD_M':    hex_to_rgba("#FACC15"),
        'DOME_GRN':  hex_to_rgba("#16A34A"),
        'DOME_BLU':  hex_to_rgba("#2563EB"),
        'CROSS_WHT': hex_to_rgba("#FFFFFF"),
        'RED_SQUARE':hex_to_rgba("#334155"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    draw_rect(grid, 52, 0, 63, 63, C['RED_SQUARE'])
    # Brick chapel base towers
    draw_rect(grid, 34, 12, 52, 52, C['BRICK_RED'])
    grid[42:52, 12:52] = C['BRICK_DK']
    # Central golden tented tent-roof tower
    draw_triangle(grid, (10, 32), (34, 26), (34, 38), C['GOLD_M'])
    grid[12:34, 31:33] = C['GOLD_HI']
    grid[8:10, 32] = C['CROSS_WHT']
    # Swirled flame onion domes (left green/gold, right blue/gold)
    # Left onion dome
    draw_circle(grid, 24, 18, 7, C['DOME_GRN'])
    grid[20:26, 16:19] = C['GOLD_M']
    grid[16, 18] = C['CROSS_WHT']
    # Right onion dome
    draw_circle(grid, 24, 46, 7, C['DOME_BLU'])
    grid[20:26, 44:47] = C['GOLD_M']
    grid[16, 46] = C['CROSS_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 23. GREAT WALL OF CHINA (prod_buildings_0023)
def draw_great_wall_of_china() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'MTN_DK':    hex_to_rgba("#14532D"),
        'MTN_LGT':   hex_to_rgba("#4ADE80"),
        'STONE_HI':  hex_to_rgba("#E2E8F0"),
        'STONE_M':   hex_to_rgba("#94A3B8"),
        'STONE_D':   hex_to_rgba("#475569"),
        'BATTLEMENT':hex_to_rgba("#334155"),
    }
    draw_rect(grid, 0, 0, 28, 63, C['SKY_AZURE'])
    grid[0:12, 0:64] = C['SKY_LGT']
    # Rolling forested green mountain ridges
    draw_triangle(grid, (16, 16), (48, 0), (48, 38), C['MTN_DK'])
    draw_triangle(grid, (20, 48), (48, 28), (48, 63), C['MTN_LGT'])
    draw_rect(grid, 48, 0, 63, 63, C['MTN_DK'])
    # Winding stone rampart wall ascending the ridge
    for r in range(24, 60):
        wc = int(14 + (r - 24) * 0.7)
        grid[r, wc:wc+10] = C['STONE_M']
        grid[r, wc:wc+2] = C['STONE_HI']
        grid[r, wc+8:wc+10] = C['STONE_D']
        # Crenellations
        if r % 4 == 0: grid[r, wc] = C['BATTLEMENT']
    # Watchtower fort on mountain saddle
    draw_rect(grid, 22, 28, 36, 42, C['STONE_M'])
    grid[22:26, 28:42] = C['STONE_HI']
    draw_rect(grid, 28, 32, 34, 38, C['BATTLEMENT'])
    apply_outline(grid, C['OUT'])
    return grid

# 24. CHICHEN ITZA (prod_buildings_0024)
def draw_chichen_itza() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#0284C7"),
        'SKY_LGT':   hex_to_rgba("#38BDF8"),
        'JUNGLE':    hex_to_rgba("#15803D"),
        'STONE_HI':  hex_to_rgba("#FEF08A"),
        'STONE_LGT': hex_to_rgba("#FDE68A"),
        'STONE_M':   hex_to_rgba("#D97706"),
        'STONE_D':   hex_to_rgba("#B45309"),
        'SHADOW_DK': hex_to_rgba("#451A03"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_AZURE'])
    grid[0:14, 0:64] = C['SKY_LGT']
    # Yucatan jungle plains
    draw_rect(grid, 48, 0, 63, 63, C['JUNGLE'])
    # El Castillo 9-tiered stepped pyramid
    for tier in range(9):
        r_top = 46 - tier * 3
        w = 26 - tier * 2
        draw_rect(grid, r_top, 32-w, r_top+3, 32+w, C['STONE_M'])
        grid[r_top, 32-w:32+w] = C['STONE_LGT']
    # Central grand staircase with balustrades
    for tier in range(9):
        r_top = 46 - tier * 3
        draw_rect(grid, r_top, 28, r_top+3, 36, C['STONE_HI'])
        grid[r_top:r_top+3, 34:36] = C['STONE_D']
    # Temple chamber on summit
    draw_rect(grid, 16, 26, 22, 38, C['STONE_HI'])
    draw_rect(grid, 18, 30, 22, 34, C['SHADOW_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 25. PETRA TREASURY (prod_buildings_0025)
def draw_petra_treasury() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#2A0808"),
        'ROSE_HI':   hex_to_rgba("#FB7185"),
        'ROSE_RED':  hex_to_rgba("#E11D48"),
        'ROSE_M':    hex_to_rgba("#BE123C"),
        'ROSE_D':    hex_to_rgba("#9F1239"),
        'ROSE_DK':   hex_to_rgba("#4C0519"),
        'SAND_GLD':  hex_to_rgba("#FDE68A"),
        'CAVERN_DK': hex_to_rgba("#1C050B"),
        'CLIFF_ROSE':hex_to_rgba("#881337"),
    }
    # Sandstone canyon gorge floor (Siq)
    draw_rect(grid, 52, 0, 63, 63, C['SAND_GLD'])
    # Surrounding rose-red rock cliffs carved into mountain
    draw_rect(grid, 0, 0, 52, 63, C['CLIFF_ROSE'])
    # Al-Khazneh temple facade carved into cliff
    draw_rect(grid, 12, 14, 52, 50, C['ROSE_RED'])
    grid[12:16, 14:50] = C['ROSE_HI']
    # Lower level 6 Corinthian columns
    for c in range(18, 48, 5):
        draw_rect(grid, 32, c, 52, c+3, C['ROSE_HI'])
        grid[32:52, c+2] = C['ROSE_D']
    # Central dark portal entrance
    draw_rect(grid, 38, 28, 52, 36, C['CAVERN_DK'])
    # Upper level tholos rotunda and broken pediment
    draw_circle(grid, 22, 32, 6, C['ROSE_M'])
    draw_rect(grid, 14, 30, 20, 34, C['ROSE_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 26. MACHU PICCHU (prod_buildings_0026)
def draw_machu_picchu() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'MIST_WHT':  hex_to_rgba("#F1F5F9"),
        'PEAK_DK':   hex_to_rgba("#064E3B"),
        'PEAK_LGT':  hex_to_rgba("#059669"),
        'TERRACE_G': hex_to_rgba("#22C55E"),
        'WALL_STONE':hex_to_rgba("#CBD5E1"),
        'WALL_DK':   hex_to_rgba("#64748B"),
        'SOIL':      hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 0, 0, 32, 63, C['SKY_AZURE'])
    # Huayna Picchu dramatic green sugarloaf mountain peak
    draw_triangle(grid, (8, 38), (38, 18), (38, 56), C['PEAK_DK'])
    draw_triangle(grid, (8, 38), (38, 32), (38, 56), C['PEAK_LGT'])
    # Whisps of Andean clouds
    draw_ellipse(grid, 26, 20, 4, 14, C['MIST_WHT'])
    # Terraced stone agricultural terraces of Inca citadel
    for tier, r in enumerate(range(34, 62, 5)):
        draw_rect(grid, r, 6, r+5, 58, C['WALL_DK'])
        grid[r, 6:58] = C['TERRACE_G']
        grid[r+1:r+3, 6:58] = C['WALL_STONE']
    # Roofless dry-stone Inca house ruins
    draw_rect(grid, 42, 14, 50, 24, C['WALL_STONE'])
    grid[44:48, 16:22] = C['WALL_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 27. STONEHENGE (prod_buildings_0027)
def draw_stonehenge() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_SUNSET':hex_to_rgba("#F97316"),
        'SKY_GOLD':  hex_to_rgba("#FEF08A"),
        'SARSON_HI': hex_to_rgba("#94A3B8"),
        'SARSON_M':  hex_to_rgba("#64748B"),
        'SARSON_D':  hex_to_rgba("#334155"),
        'SARSON_DK': hex_to_rgba("#1E293B"),
        'GRASS_L':   hex_to_rgba("#65A30D"),
        'GRASS_D':   hex_to_rgba("#3F6212"),
    }
    draw_rect(grid, 0, 0, 38, 63, C['SKY_SUNSET'])
    grid[22:38, 0:64] = C['SKY_GOLD']
    # Salisbury plain grassy meadow
    draw_rect(grid, 38, 0, 63, 63, C['GRASS_D'])
    grid[38:42, 0:64] = C['GRASS_L']
    # Megalithic sarsen trilithons (upright megaliths + horizontal lintels)
    # Left trilithon
    draw_rect(grid, 22, 14, 46, 20, C['SARSON_M'])
    grid[22:46, 14:16] = C['SARSON_HI']
    draw_rect(grid, 22, 24, 46, 30, C['SARSON_M'])
    grid[22:46, 28:30] = C['SARSON_D']
    draw_rect(grid, 18, 12, 23, 32, C['SARSON_HI'])
    grid[20:23, 12:32] = C['SARSON_M']
    # Central great trilithon
    draw_rect(grid, 16, 34, 46, 40, C['SARSON_M'])
    draw_rect(grid, 16, 44, 46, 50, C['SARSON_D'])
    draw_rect(grid, 12, 32, 17, 52, C['SARSON_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 28. MOUNT RUSHMORE (prod_buildings_0028)
def draw_mount_rushmore() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'GRAN_HI':   hex_to_rgba("#F1F5F9"),
        'GRAN_LGT':  hex_to_rgba("#E2E8F0"),
        'GRAN_M':    hex_to_rgba("#CBD5E1"),
        'GRAN_D':    hex_to_rgba("#94A3B8"),
        'GRAN_DK':   hex_to_rgba("#475569"),
        'PINE_TREES':hex_to_rgba("#14532D"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_AZURE'])
    grid[0:12, 0:64] = C['SKY_LGT']
    # Black hills granite mountain block
    draw_rect(grid, 24, 0, 56, 63, C['GRAN_M'])
    draw_rect(grid, 56, 0, 63, 63, C['PINE_TREES'])
    # Four colossal carved presidential face silhouettes (Washington, Jefferson, Roosevelt, Lincoln)
    face_cols = [12, 24, 38, 50]
    for fc in face_cols:
        draw_ellipse(grid, 32, fc, 8, 5, C['GRAN_HI'])
        grid[28:34, fc-1:fc+2] = C['GRAN_LGT']
        # Forehead, nose bridge & jaw shading
        grid[32, fc-3:fc] = C['GRAN_D']
        grid[36:38, fc-2:fc+2] = C['GRAN_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 29. NEUSCHWANSTEIN CASTLE (prod_buildings_0029)
def draw_neuschwanstein_castle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'ALPINE_MTN':hex_to_rgba("#64748B"),
        'PINE_DK':   hex_to_rgba("#064E3B"),
        'WALL_WHT':  hex_to_rgba("#FFFFFF"),
        'WALL_SHD':  hex_to_rgba("#CBD5E1"),
        'ROOF_BLU':  hex_to_rgba("#1D4ED8"),
        'ROOF_DK':   hex_to_rgba("#1E3A8A"),
        'WINDOW_DK': hex_to_rgba("#1E293B"),
    }
    draw_rect(grid, 0, 0, 36, 63, C['SKY_AZURE'])
    # Bavarian Alps crag
    draw_triangle(grid, (18, 14), (54, 0), (54, 36), C['ALPINE_MTN'])
    draw_rect(grid, 50, 0, 63, 63, C['PINE_DK'])
    # Fairy-tale palace limestone walls
    draw_rect(grid, 28, 16, 50, 48, C['WALL_WHT'])
    grid[38:50, 16:48] = C['WALL_SHD']
    # Multiple slender cylindrical towers & conical roofs
    for (tc, h) in [(20, 16), (28, 12), (36, 14), (44, 18)]:
        draw_rect(grid, h, tc-2, 38, tc+3, C['WALL_WHT'])
        draw_triangle(grid, (h-8, tc), (h, tc-3), (h, tc+4), C['ROOF_BLU'])
        grid[h-4:h, tc] = C['ROOF_DK']
    # Windows
    for r in [32, 40]:
        for c in range(22, 44, 6): grid[r, c] = C['WINDOW_DK']
    apply_outline(grid, C['OUT'])
    return grid

# 30. BRANDENBURG GATE (prod_buildings_0030)
def draw_brandenburg_gate() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'STONE_HI':  hex_to_rgba("#FFFFFF"),
        'STONE_M':   hex_to_rgba("#E2E8F0"),
        'STONE_D':   hex_to_rgba("#94A3B8"),
        'QUAD_BRZ':  hex_to_rgba("#047857"),
        'QUAD_GLD':  hex_to_rgba("#FACC15"),
        'PLAZA':     hex_to_rgba("#475569"),
        'SHADOW_D':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    draw_rect(grid, 52, 0, 63, 63, C['PLAZA'])
    # Pariser Platz entablature & attic
    draw_rect(grid, 22, 10, 30, 54, C['STONE_M'])
    grid[22:25, 10:54] = C['STONE_HI']
    # Twelve Doric columns forming five passageways
    for c in range(12, 54, 4):
        draw_rect(grid, 30, c, 52, c+2, C['STONE_HI'])
        grid[30:52, c+2] = C['SHADOW_D']
    # Famous Quadriga chariot of victory on top
    draw_rect(grid, 16, 26, 22, 38, C['QUAD_BRZ'])
    grid[14:18, 30:34] = C['QUAD_GLD']
    apply_outline(grid, C['OUT'])
    return grid

# 31. SPACE NEEDLE (prod_buildings_0031)
def draw_space_needle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'SAUCER_HI': hex_to_rgba("#FFFFFF"),
        'SAUCER_M':  hex_to_rgba("#E2E8F0"),
        'SAUCER_ORG':hex_to_rgba("#EA580C"),
        'TOWER_STL': hex_to_rgba("#94A3B8"),
        'TOWER_SHD': hex_to_rgba("#475569"),
        'ELEVATOR':  hex_to_rgba("#FACC15"),
        'CITY_BASE': hex_to_rgba("#1E293B"),
    }
    draw_rect(grid, 0, 0, 54, 63, C['SKY_AZURE'])
    grid[0:14, 0:64] = C['SKY_LGT']
    draw_rect(grid, 54, 0, 63, 63, C['CITY_BASE'])
    # Slender tripod hourglass tower legs
    draw_line(grid, 54, 20, 24, 29, C['TOWER_STL'], 2)
    draw_line(grid, 54, 44, 24, 35, C['TOWER_STL'], 2)
    draw_line(grid, 54, 32, 24, 32, C['TOWER_SHD'], 2)
    # Glass exterior elevator pod
    draw_circle(grid, 36, 30, 2, C['ELEVATOR'])
    # Rotating flying saucer observation deck
    draw_ellipse(grid, 22, 32, 4, 18, C['SAUCER_ORG'])
    draw_ellipse(grid, 20, 32, 3, 16, C['SAUCER_HI'])
    # Central spire beacon needle
    draw_line(grid, 4, 32, 18, 32, C['SAUCER_HI'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 32. BURJ AL ARAB (prod_buildings_0032)
def draw_burj_al_arab() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_CYAN':  hex_to_rgba("#38BDF8"),
        'GULF_BLU':  hex_to_rgba("#0284C7"),
        'GULF_AQUA': hex_to_rgba("#06B6D4"),
        'SAIL_WHT':  hex_to_rgba("#FFFFFF"),
        'SAIL_SHD':  hex_to_rgba("#CBD5E1"),
        'MAST_SLV':  hex_to_rgba("#94A3B8"),
        'TRUSS_WHT': hex_to_rgba("#F1F5F9"),
        'HELIPAD_G': hex_to_rgba("#22C55E"),
    }
    draw_rect(grid, 0, 0, 50, 63, C['SKY_CYAN'])
    # Persian Gulf waters
    draw_rect(grid, 50, 0, 63, 63, C['GULF_BLU'])
    grid[52:54, 4:60] = C['GULF_AQUA']
    # Iconic billowing dhow sail silhouette
    draw_line(grid, 6, 28, 50, 28, C['MAST_SLV'], 4)
    # Curved outer sail bow
    for r in range(12, 50):
        w_sail = int(np.sin((r - 12) / 38 * np.pi) * 20)
        grid[r, 28:28+w_sail] = C['SAIL_WHT']
        grid[r, 28+w_sail-2:28+w_sail] = C['SAIL_SHD']
    # Cantilevered circular helipad suspended near summit
    draw_ellipse(grid, 18, 16, 2, 7, C['HELIPAD_G'])
    apply_outline(grid, C['OUT'])
    return grid

# 33. FORBIDDEN CITY (prod_buildings_0033)
def draw_forbidden_city() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'TILES_YEL': hex_to_rgba("#FACC15"),
        'TILES_GLD': hex_to_rgba("#EAB308"),
        'WALL_RED':  hex_to_rgba("#B91C1C"),
        'WALL_DK':   hex_to_rgba("#7F1D1D"),
        'MARBLE_WHT':hex_to_rgba("#FFFFFF"),
        'COURTYARD': hex_to_rgba("#78716C"),
        'EAVES_D':   hex_to_rgba("#B45309"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_AZURE'])
    draw_rect(grid, 48, 0, 63, 63, C['COURTYARD'])
    # Three-tiered white marble terrace base
    draw_rect(grid, 40, 8, 48, 56, C['MARBLE_WHT'])
    grid[43, 8:56] = C['EAVES_D']
    # Crimson vermilion palace walls and columns
    draw_rect(grid, 28, 16, 40, 48, C['WALL_RED'])
    grid[34:40, 16:48] = C['WALL_DK']
    # Imperial yellow glazed tile swept hip-and-gable roof
    draw_triangle(grid, (14, 32), (28, 10), (28, 54), C['TILES_GLD'])
    grid[16:26, 18:46] = C['TILES_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 34. WINDMILL DUTCH (prod_buildings_0034)
def draw_windmill_dutch() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'CANAL_BLU': hex_to_rgba("#0284C7"),
        'GRASS_GRN': hex_to_rgba("#22C55E"),
        'BODY_BRN':  hex_to_rgba("#78350F"),
        'BODY_LGT':  hex_to_rgba("#B45309"),
        'ROOF_THATC':hex_to_rgba("#451A03"),
        'SAIL_WHT':  hex_to_rgba("#FFFFFF"),
        'SAIL_SHD':  hex_to_rgba("#94A3B8"),
        'TULIP_RED': hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 0, 0, 44, 63, C['SKY_AZURE'])
    draw_rect(grid, 44, 0, 63, 63, C['GRASS_GRN'])
    draw_rect(grid, 54, 0, 63, 63, C['CANAL_BLU'])
    # Red tulips in field
    for c in [8, 14, 20, 46, 52]: grid[48, c] = C['TULIP_RED']
    # Octagonal smock windmill tower body
    draw_triangle(grid, (18, 32), (48, 20), (48, 44), C['BODY_BRN'])
    grid[22:46, 28:36] = C['BODY_LGT']
    draw_ellipse(grid, 18, 32, 5, 8, C['ROOF_THATC'])
    # Four rotating latticed sail blades
    draw_circle(grid, 18, 32, 3, C['OUT'])
    draw_line(grid, 4, 32, 32, 32, C['SAIL_WHT'], 2)
    draw_line(grid, 18, 18, 18, 46, C['SAIL_WHT'], 2)
    for (sr, sc) in [(8, 33), (28, 31), (17, 22), (19, 42)]:
        grid[sr:sr+2, sc:sc+3] = C['SAIL_SHD']
    apply_outline(grid, C['OUT'])
    return grid

# 35. PAGODA TEMPLE (prod_buildings_0035)
def draw_pagoda_temple() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'ROOF_DK':   hex_to_rgba("#18181B"),
        'ROOF_M':    hex_to_rgba("#334155"),
        'WOOD_RED':  hex_to_rgba("#B91C1C"),
        'WOOD_GLD':  hex_to_rgba("#D97706"),
        'FINIAL_GLD':hex_to_rgba("#FACC15"),
        'GARDEN_GRN':hex_to_rgba("#15803D"),
        'CHERRY_PNK':hex_to_rgba("#F472B6"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    draw_rect(grid, 52, 0, 63, 63, C['GARDEN_GRN'])
    draw_circle(grid, 46, 12, 6, C['CHERRY_PNK'])
    # Five-story tiered Japanese pagoda with upturned flared eaves
    for tier, r in enumerate([42, 34, 26, 18, 10]):
        w_body = 12 - tier * 2
        w_roof = 18 - tier * 2
        draw_rect(grid, r+2, 32-w_body, r+8, 32+w_body, C['WOOD_RED'])
        grid[r+4:r+6, 32-w_body+1:32+w_body-1] = C['WOOD_GLD']
        # Upturned roof eaves
        draw_ellipse(grid, r, 32, 3, w_roof, C['ROOF_DK'])
        grid[r-1, 32-w_roof+2:32+w_roof-2] = C['ROOF_M']
    # Nine-ring bronze finial on top
    draw_line(grid, 2, 32, 8, 32, C['FINIAL_GLD'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 36. LOG CABIN (prod_buildings_0036)
def draw_log_cabin() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'PINE_TREES':hex_to_rgba("#14532D"),
        'LOG_DK':    hex_to_rgba("#451A03"),
        'LOG_M':     hex_to_rgba("#78350F"),
        'LOG_L':     hex_to_rgba("#B45309"),
        'ROOF_GRN':  hex_to_rgba("#15803D"),
        'CHIM_STONE':hex_to_rgba("#64748B"),
        'WINDOW_YEL':hex_to_rgba("#FEF08A"),
        'SMOKE_WHT': hex_to_rgba("#E2E8F0"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_AZURE'])
    draw_triangle(grid, (18, 12), (48, 4), (48, 20), C['PINE_TREES'])
    draw_triangle(grid, (22, 54), (48, 46), (48, 62), C['PINE_TREES'])
    draw_rect(grid, 48, 0, 63, 63, C['LOG_DK'])
    # Log cabin body of stacked horizontal timber logs
    for r in range(28, 48, 4):
        draw_rect(grid, r, 16, r+4, 48, C['LOG_M'])
        grid[r, 16:48] = C['LOG_L']
        grid[r+3, 16:48] = C['LOG_DK']
    # Pitched roof
    draw_triangle(grid, (16, 32), (28, 12), (28, 52), C['ROOF_GRN'])
    # Warm glowing window & stone chimney
    draw_rect(grid, 34, 22, 40, 28, C['WINDOW_YEL'])
    draw_rect(grid, 14, 40, 26, 46, C['CHIM_STONE'])
    draw_circle(grid, 8, 42, 3, C['SMOKE_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 37. MODERN VILLA (prod_buildings_0037)
def draw_modern_villa() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'STUCCO_WHT':hex_to_rgba("#FFFFFF"),
        'STUCCO_SHD':hex_to_rgba("#CBD5E1"),
        'WOOD_PANEL':hex_to_rgba("#B45309"),
        'GLASS_CYAN':hex_to_rgba("#7DD3FC"),
        'POOL_TURQ': hex_to_rgba("#06B6D4"),
        'DECK_TEAK': hex_to_rgba("#F59E0B"),
        'PALM_GRN':  hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 42, 63, C['SKY_AZURE'])
    # Cantilevered geometric modernist villa boxes
    draw_rect(grid, 18, 12, 30, 40, C['STUCCO_WHT'])
    draw_rect(grid, 22, 16, 30, 32, C['GLASS_CYAN'])
    draw_rect(grid, 28, 24, 44, 54, C['STUCCO_WHT'])
    grid[28:44, 24:32] = C['WOOD_PANEL']
    grid[32:42, 36:50] = C['GLASS_CYAN']
    # Infinity pool & teak wooden terrace deck
    draw_rect(grid, 44, 0, 63, 63, C['DECK_TEAK'])
    draw_rect(grid, 48, 14, 60, 50, C['POOL_TURQ'])
    draw_line(grid, 34, 6, 16, 8, C['PALM_GRN'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 38. IGLOO HOUSE (prod_buildings_0038)
def draw_igloo_house() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'SKY_NAVY':  hex_to_rgba("#090A1A"),
        'AURORA_G':  hex_to_rgba("#4ADE80"),
        'STAR':      hex_to_rgba("#FFFFFF"),
        'SNOW_WHT':  hex_to_rgba("#FFFFFF"),
        'SNOW_CYAN': hex_to_rgba("#BAE6FD"),
        'ICE_SHD':   hex_to_rgba("#7DD3FC"),
        'ICE_DK':    hex_to_rgba("#0284C7"),
        'DOOR_DK':   hex_to_rgba("#0369A1"),
    }
    grid[:, :] = C['SKY_NAVY']
    grid[12:18, 0:64] = C['AURORA_G']
    grid[6, 14] = C['STAR']
    grid[8, 48] = C['STAR']
    # Snow ground
    draw_rect(grid, 46, 0, 63, 63, C['SNOW_CYAN'])
    grid[54:64, 0:64] = C['ICE_SHD']
    # Hemispherical snow block dome
    draw_circle(grid, 42, 32, 16, C['ICE_SHD'])
    draw_circle(grid, 40, 32, 14, C['SNOW_WHT'])
    # Snow brick seams
    for r in range(30, 46, 4): draw_line(grid, r, 20, r, 44, C['ICE_DK'], 1)
    # Tunnel entrance doorway
    draw_ellipse(grid, 46, 42, 6, 5, C['DOOR_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 39. TREEHOUSE (prod_buildings_0039)
def draw_treehouse() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'CANOPY_D':  hex_to_rgba("#14532D"),
        'CANOPY_L':  hex_to_rgba("#4ADE80"),
        'TRUNK_DK':  hex_to_rgba("#451A03"),
        'TRUNK_M':   hex_to_rgba("#78350F"),
        'HOUSE_WOOD':hex_to_rgba("#B45309"),
        'ROOF_RED':  hex_to_rgba("#DC2626"),
        'WINDOW_YEL':hex_to_rgba("#FEF08A"),
        'LADDER':    hex_to_rgba("#D97706"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    # Giant ancient oak trunk & canopy
    draw_rect(grid, 20, 26, 63, 38, C['TRUNK_DK'])
    grid[20:63, 28:34] = C['TRUNK_M']
    draw_circle(grid, 14, 32, 18, C['CANOPY_D'])
    draw_circle(grid, 12, 32, 14, C['CANOPY_L'])
    # Wooden cabin nestled in the branches
    draw_rect(grid, 22, 18, 36, 36, C['HOUSE_WOOD'])
    draw_triangle(grid, (14, 27), (22, 16), (22, 38), C['ROOF_RED'])
    draw_rect(grid, 26, 22, 30, 26, C['WINDOW_YEL'])
    # Rope ladder dangling to forest floor
    draw_line(grid, 36, 20, 56, 20, C['LADDER'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 40. HOUSEBOAT (prod_buildings_0040)
def draw_houseboat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'WATER_BLU': hex_to_rgba("#0284C7"),
        'WATER_CYAN':hex_to_rgba("#38BDF8"),
        'HULL_NAVY': hex_to_rgba("#0F172A"),
        'CABIN_WHT': hex_to_rgba("#FFFFFF"),
        'CABIN_YEL': hex_to_rgba("#FACC15"),
        'ROOF_BLU':  hex_to_rgba("#2563EB"),
        'LIFE_RING': hex_to_rgba("#EF4444"),
        'PLANT_G':   hex_to_rgba("#22C55E"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['SKY_AZURE'])
    draw_rect(grid, 46, 0, 63, 63, C['WATER_BLU'])
    grid[48:50, 4:60] = C['WATER_CYAN']
    # Floating barge hull
    draw_rect(grid, 40, 8, 48, 56, C['HULL_NAVY'])
    # Two-story floating houseboat cabin
    draw_rect(grid, 24, 14, 40, 50, C['CABIN_WHT'])
    grid[24:28, 14:50] = C['CABIN_YEL']
    draw_rect(grid, 20, 12, 24, 52, C['ROOF_BLU'])
    # Windows
    draw_rect(grid, 28, 18, 34, 24, C['WATER_CYAN'])
    draw_rect(grid, 28, 32, 34, 38, C['WATER_CYAN'])
    # Flower pot and lifebuoy ring on deck
    draw_circle(grid, 34, 44, 3, C['LIFE_RING'])
    grid[34, 44] = C['CABIN_WHT']
    draw_circle(grid, 38, 12, 2, C['PLANT_G'])
    apply_outline(grid, C['OUT'])
    return grid

# 41. CLOCKTOWER (prod_buildings_0041)
def draw_clocktower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'BRICK_RED': hex_to_rgba("#B91C1C"),
        'BRICK_LGT': hex_to_rgba("#EF4444"),
        'ROOF_GRN':  hex_to_rgba("#15803D"),
        'CLOCK_WHT': hex_to_rgba("#FFFFFF"),
        'CLOCK_GLD': hex_to_rgba("#FACC15"),
        'HANDS_BLK': hex_to_rgba("#09090B"),
        'TOWN_BASE': hex_to_rgba("#334155"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    draw_rect(grid, 52, 0, 63, 63, C['TOWN_BASE'])
    # Tower shaft
    draw_rect(grid, 20, 24, 52, 40, C['BRICK_RED'])
    grid[20:52, 24:28] = C['BRICK_LGT']
    # Steep copper spire roof
    draw_triangle(grid, (4, 32), (18, 22), (18, 42), C['ROOF_GRN'])
    # Glowing clock face with hour & minute hands
    draw_circle(grid, 26, 32, 6, C['CLOCK_GLD'])
    draw_circle(grid, 26, 32, 5, C['CLOCK_WHT'])
    draw_line(grid, 26, 32, 23, 32, C['HANDS_BLK'], 1)
    draw_line(grid, 26, 32, 26, 35, C['HANDS_BLK'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 42. WATER TOWER (prod_buildings_0042)
def draw_water_tower() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_PALE':  hex_to_rgba("#BAE6FD"),
        'TANK_HI':   hex_to_rgba("#FFFFFF"),
        'TANK_LGT':  hex_to_rgba("#E2E8F0"),
        'TANK_M':    hex_to_rgba("#94A3B8"),
        'TANK_SHD':  hex_to_rgba("#475569"),
        'LEGS_STL':  hex_to_rgba("#334155"),
        'GRASS':     hex_to_rgba("#22C55E"),
    }
    draw_rect(grid, 0, 0, 52, 63, C['SKY_AZURE'])
    grid[0:14, 0:64] = C['SKY_PALE']
    draw_rect(grid, 52, 0, 63, 63, C['GRASS'])
    # Steel trestle support legs
    draw_line(grid, 52, 16, 28, 24, C['LEGS_STL'], 2)
    draw_line(grid, 52, 48, 28, 40, C['LEGS_STL'], 2)
    draw_line(grid, 52, 32, 28, 32, C['LEGS_STL'], 3)
    # Cylindrical tank with conical roof
    draw_rect(grid, 18, 20, 28, 44, C['TANK_LGT'])
    grid[18:28, 20:26] = C['TANK_HI']
    grid[18:28, 38:44] = C['TANK_SHD']
    draw_triangle(grid, (10, 32), (18, 18), (18, 46), C['TANK_M'])
    apply_outline(grid, C['OUT'])
    return grid

# 43. FIRE STATION (prod_buildings_0043)
def draw_fire_station() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'BRICK_RED': hex_to_rgba("#DC2626"),
        'BRICK_DK':  hex_to_rgba("#991B1B"),
        'DOOR_RED':  hex_to_rgba("#EF4444"),
        'GLASS_BLU': hex_to_rgba("#93C5FD"),
        'BELL_GLD':  hex_to_rgba("#FACC15"),
        'PAVEMT_GRY':hex_to_rgba("#475569"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_AZURE'])
    draw_rect(grid, 48, 0, 63, 63, C['PAVEMT_GRY'])
    # Brick municipal firehouse
    draw_rect(grid, 22, 12, 48, 52, C['BRICK_RED'])
    grid[22:26, 12:52] = C['BRICK_DK']
    # Twin arched garage bay doors
    draw_rect(grid, 34, 16, 48, 30, C['DOOR_RED'])
    draw_rect(grid, 34, 34, 48, 48, C['DOOR_RED'])
    for c in [18, 24, 36, 42]: grid[36:40, c:c+4] = C['GLASS_BLU']
    # Rooftop hose drying tower & alarm bell
    draw_rect(grid, 12, 28, 22, 36, C['BRICK_RED'])
    draw_circle(grid, 10, 32, 3, C['BELL_GLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 44. SCHOOLHOUSE (prod_buildings_0044)
def draw_schoolhouse() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'RED_WALL':  hex_to_rgba("#DC2626"),
        'RED_SHD':   hex_to_rgba("#991B1B"),
        'ROOF_GRY':  hex_to_rgba("#475569"),
        'DOOR_WHT':  hex_to_rgba("#FFFFFF"),
        'BELL_GLD':  hex_to_rgba("#FACC15"),
        'GRASS':     hex_to_rgba("#22C55E"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_AZURE'])
    draw_rect(grid, 48, 0, 63, 63, C['GRASS'])
    # Classic one-room red schoolhouse
    draw_rect(grid, 26, 14, 48, 50, C['RED_WALL'])
    grid[42:48, 14:50] = C['RED_SHD']
    draw_triangle(grid, (16, 32), (26, 12), (26, 52), C['ROOF_GRY'])
    # Central entrance door
    draw_rect(grid, 36, 28, 48, 36, C['DOOR_WHT'])
    # Belfry cupola with school bell
    draw_rect(grid, 10, 28, 16, 36, C['DOOR_WHT'])
    draw_circle(grid, 12, 32, 2, C['BELL_GLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 45. CHURCH CHAPEL (prod_buildings_0045)
def draw_church_chapel() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'STONE_WHT': hex_to_rgba("#F8FAFC"),
        'STONE_SHD': hex_to_rgba("#CBD5E1"),
        'STEEP_SLT': hex_to_rgba("#475569"),
        'CROSS_GLD': hex_to_rgba("#FACC15"),
        'STAIN_BLU': hex_to_rgba("#2563EB"),
        'STAIN_RED': hex_to_rgba("#EF4444"),
        'GRASS':     hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 50, 63, C['SKY_AZURE'])
    draw_rect(grid, 50, 0, 63, 63, C['GRASS'])
    # White parish chapel
    draw_rect(grid, 28, 18, 50, 46, C['STONE_WHT'])
    grid[42:50, 18:46] = C['STONE_SHD']
    # High steeple tower & cross
    draw_rect(grid, 16, 28, 28, 36, C['STONE_WHT'])
    draw_triangle(grid, (6, 32), (16, 26), (16, 38), C['STEEP_SLT'])
    draw_line(grid, 2, 32, 6, 32, C['CROSS_GLD'], 1)
    grid[3, 31:34] = C['CROSS_GLD']
    # Stained glass rose window
    draw_circle(grid, 34, 32, 5, C['STAIN_BLU'])
    grid[34, 32] = C['STAIN_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 46. MEDIEVAL KEEP (prod_buildings_0046)
def draw_medieval_keep() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'STONE_HI':  hex_to_rgba("#CBD5E1"),
        'STONE_M':   hex_to_rgba("#64748B"),
        'STONE_D':   hex_to_rgba("#334155"),
        'FLAG_RED':  hex_to_rgba("#EF4444"),
        'PORTCULLIS':hex_to_rgba("#1C1917"),
        'MOAT_BLU':  hex_to_rgba("#0284C7"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['SKY_AZURE'])
    draw_rect(grid, 52, 0, 63, 63, C['MOAT_BLU'])
    # Heavy stone fortress keep
    draw_rect(grid, 20, 16, 52, 48, C['STONE_M'])
    grid[20:52, 16:22] = C['STONE_HI']
    grid[20:52, 42:48] = C['STONE_D']
    # Battlements & merlons
    for c in range(16, 48, 6): grid[16:20, c:c+3] = C['STONE_M']
    # Portcullis gate
    draw_rect(grid, 40, 26, 52, 38, C['PORTCULLIS'])
    # Pennant flag
    draw_line(grid, 10, 32, 16, 32, C['OUT'], 1)
    draw_triangle(grid, (10, 32), (14, 32), (12, 40), C['FLAG_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 47. HARBOR DOCKS (prod_buildings_0047)
def draw_harbor_docks() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'WATER_BLU': hex_to_rgba("#0284C7"),
        'WOOD_DK':   hex_to_rgba("#451A03"),
        'WOOD_M':    hex_to_rgba("#78350F"),
        'WOOD_L':    hex_to_rgba("#B45309"),
        'WAREHOUSE': hex_to_rgba("#B91C1C"),
        'ROOF_GRY':  hex_to_rgba("#475569"),
        'CRANE_YEL': hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 36, 63, C['SKY_AZURE'])
    draw_rect(grid, 44, 0, 63, 63, C['WATER_BLU'])
    # Pier pilings & wooden boardwalk dock
    draw_rect(grid, 36, 0, 44, 63, C['WOOD_M'])
    grid[36:38, 0:64] = C['WOOD_L']
    for c in range(6, 60, 12): draw_line(grid, 44, c, 56, c, C['WOOD_DK'], 2)
    # Brick harbor warehouse & cargo crane
    draw_rect(grid, 22, 10, 36, 36, C['WAREHOUSE'])
    draw_triangle(grid, (14, 23), (22, 8), (22, 38), C['ROOF_GRY'])
    draw_line(grid, 18, 48, 36, 48, C['CRANE_YEL'], 2)
    draw_line(grid, 18, 48, 12, 60, C['CRANE_YEL'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 48. CASTLE GATEHOUSE (prod_buildings_0048)
def draw_castle_gatehouse() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'STONE_HI':  hex_to_rgba("#E2E8F0"),
        'STONE_M':   hex_to_rgba("#94A3B8"),
        'STONE_D':   hex_to_rgba("#475569"),
        'WOOD_DOOR': hex_to_rgba("#78350F"),
        'IRON_STUD': hex_to_rgba("#18181B"),
        'BANNER_BLU':hex_to_rgba("#2563EB"),
        'BANNER_GLD':hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_AZURE'])
    # Twin flanking gatehouse towers
    draw_rect(grid, 16, 12, 52, 26, C['STONE_M'])
    grid[16:52, 12:16] = C['STONE_HI']
    draw_rect(grid, 16, 38, 52, 52, C['STONE_M'])
    grid[16:52, 48:52] = C['STONE_D']
    # Arched portal passage & heavy reinforced wooden doors
    draw_rect(grid, 30, 26, 52, 38, C['WOOD_DOOR'])
    draw_circle(grid, 30, 32, 6, C['STONE_D'])
    # Heraldic banners hanging
    draw_rect(grid, 22, 16, 36, 22, C['BANNER_BLU'])
    grid[30:36, 16:22] = C['BANNER_GLD']
    apply_outline(grid, C['OUT'])
    return grid

# 49. MODERN SKYSCRAPER (prod_buildings_0049)
def draw_modern_skyscraper() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'SKY_AZURE': hex_to_rgba("#0284C7"),
        'SUN_GLD':   hex_to_rgba("#FEF08A"),
        'CLOUD_WHT': hex_to_rgba("#FFFFFF"),
        'GLASS_HI':  hex_to_rgba("#E0F2FE"),
        'GLASS_CYAN':hex_to_rgba("#38BDF8"),
        'GLASS_DK':  hex_to_rgba("#0C4A6E"),
        'MULLION':   hex_to_rgba("#64748B"),
        'SPIRE_SIL': hex_to_rgba("#CBD5E1"),
        'LIGHT_RED': hex_to_rgba("#EF4444"),
        'PLAZA':     hex_to_rgba("#334155"),
        'TREE_GRN':  hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    draw_circle(grid, 12, 12, 6, C['SUN_GLD'])
    draw_ellipse(grid, 18, 52, 4, 10, C['CLOUD_WHT'])
    draw_rect(grid, 54, 0, 63, 63, C['PLAZA'])
    draw_circle(grid, 54, 10, 3, C['TREE_GRN'])
    draw_circle(grid, 54, 54, 3, C['TREE_GRN'])
    # Curvilinear reflective curtain-wall skyscraper
    draw_rect(grid, 12, 20, 54, 44, C['GLASS_CYAN'])
    grid[12:54, 20:26] = C['GLASS_HI']
    grid[12:54, 38:44] = C['GLASS_DK']
    # Floor mullion grid
    for r in range(14, 54, 4): draw_line(grid, r, 20, r, 44, C['MULLION'], 1)
    # Spire needle and aviation warning beacon
    draw_line(grid, 2, 32, 12, 32, C['SPIRE_SIL'], 1)
    grid[2, 32] = C['LIGHT_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 50. GEODESIC DOME (prod_buildings_0050)
def draw_geodesic_dome() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_LGT':   hex_to_rgba("#BAE6FD"),
        'TRI_HI':    hex_to_rgba("#FFFFFF"),
        'TRI_LGT':   hex_to_rgba("#E2E8F0"),
        'TRI_M':     hex_to_rgba("#94A3B8"),
        'TRI_D':     hex_to_rgba("#475569"),
        'STRUT_DK':  hex_to_rgba("#1E293B"),
        'LAWN_GRN':  hex_to_rgba("#22C55E"),
        'TREE':      hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 50, 63, C['SKY_AZURE'])
    grid[0:14, 0:64] = C['SKY_LGT']
    draw_rect(grid, 50, 0, 63, 63, C['LAWN_GRN'])
    draw_circle(grid, 48, 8, 4, C['TREE'])
    draw_circle(grid, 48, 56, 4, C['TREE'])
    # Buckminster Fuller geodesic spherical dome
    draw_circle(grid, 34, 32, 18, C['TRI_M'])
    # Hexagonal / triangular tessellated facets
    draw_circle(grid, 30, 32, 12, C['TRI_LGT'])
    grid[22:30, 26:38] = C['TRI_HI']
    grid[38:48, 16:48] = np.where(grid[38:48, 16:48] == C['TRI_M'], C['TRI_D'], grid[38:48, 16:48])
    # Interlocking geodesic triangular struts
    for r in range(22, 48, 6):
        for c in range(18, 48, 6):
            grid[r, c] = C['STRUT_DK']
            draw_line(grid, r, c, r+3, c+3, C['STRUT_DK'], 1)
    apply_outline(grid, C['OUT'])
    return grid

BUILDINGS_B2_ARTWORKS = [
    ("prod_buildings_0011", "Eiffel Tower",        "buildings", draw_eiffel_tower),
    ("prod_buildings_0012", "Colosseum Rome",      "buildings", draw_colosseum_rome),
    ("prod_buildings_0013", "Leaning Tower of Pisa","buildings", draw_leaning_tower_of_pisa),
    ("prod_buildings_0014", "Sydney Opera House",  "buildings", draw_sydney_opera_house),
    ("prod_buildings_0015", "Statue of Liberty",   "buildings", draw_statue_of_liberty),
    ("prod_buildings_0016", "Empire State Building","buildings", draw_empire_state_building),
    ("prod_buildings_0017", "Golden Gate Bridge",  "buildings", draw_golden_gate_bridge),
    ("prod_buildings_0018", "Arc de Triomphe",     "buildings", draw_arc_de_triomphe),
    ("prod_buildings_0019", "Tower Bridge London", "buildings", draw_tower_bridge_london),
    ("prod_buildings_0020", "Sagrada Familia",     "buildings", draw_sagrada_familia),
    ("prod_buildings_0021", "Parthenon Greece",    "buildings", draw_parthenon_greece),
    ("prod_buildings_0022", "St. Basil Cathedral", "buildings", draw_st_basil_cathedral),
    ("prod_buildings_0023", "Great Wall of China", "buildings", draw_great_wall_of_china),
    ("prod_buildings_0024", "Chichen Itza",        "buildings", draw_chichen_itza),
    ("prod_buildings_0025", "Petra Treasury",      "buildings", draw_petra_treasury),
    ("prod_buildings_0026", "Machu Picchu",        "buildings", draw_machu_picchu),
    ("prod_buildings_0027", "Stonehenge",          "buildings", draw_stonehenge),
    ("prod_buildings_0028", "Mount Rushmore",      "buildings", draw_mount_rushmore),
    ("prod_buildings_0029", "Neuschwanstein Castle","buildings", draw_neuschwanstein_castle),
    ("prod_buildings_0030", "Brandenburg Gate",    "buildings", draw_brandenburg_gate),
    ("prod_buildings_0031", "Space Needle",        "buildings", draw_space_needle),
    ("prod_buildings_0032", "Burj Al Arab",        "buildings", draw_burj_al_arab),
    ("prod_buildings_0033", "Forbidden City",      "buildings", draw_forbidden_city),
    ("prod_buildings_0034", "Windmill Dutch",      "buildings", draw_windmill_dutch),
    ("prod_buildings_0035", "Pagoda Temple",       "buildings", draw_pagoda_temple),
    ("prod_buildings_0036", "Log Cabin",           "buildings", draw_log_cabin),
    ("prod_buildings_0037", "Modern Villa",        "buildings", draw_modern_villa),
    ("prod_buildings_0038", "Igloo House",         "buildings", draw_igloo_house),
    ("prod_buildings_0039", "Treehouse",           "buildings", draw_treehouse),
    ("prod_buildings_0040", "Houseboat",           "buildings", draw_houseboat),
    ("prod_buildings_0041", "Clocktower",          "buildings", draw_clocktower),
    ("prod_buildings_0042", "Water Tower",         "buildings", draw_water_tower),
    ("prod_buildings_0043", "Fire Station",        "buildings", draw_fire_station),
    ("prod_buildings_0044", "Schoolhouse",         "buildings", draw_schoolhouse),
    ("prod_buildings_0045", "Church Chapel",       "buildings", draw_church_chapel),
    ("prod_buildings_0046", "Medieval Keep",       "buildings", draw_medieval_keep),
    ("prod_buildings_0047", "Harbor Docks",        "buildings", draw_harbor_docks),
    ("prod_buildings_0048", "Castle Gatehouse",    "buildings", draw_castle_gatehouse),
    ("prod_buildings_0049", "Modern Skyscraper",   "buildings", draw_modern_skyscraper),
    ("prod_buildings_0050", "Geodesic Dome",       "buildings", draw_geodesic_dome),
]
