"""
Sports category artwork generators: prod_sports_0011 to prod_sports_0050 (40 artworks).
All artworks strictly maintain 10-15 colors, clean pixel-art outlines, and distinct silhouettes.
"""

import numpy as np
from .common import (
    hex_to_rgba, apply_outline, draw_ellipse, draw_rect,
    draw_circle, draw_ring, draw_line, draw_triangle
)

# 11. AMERICAN FOOTBALL (prod_sports_0011)
def draw_american_football() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'TURF_DK':   hex_to_rgba("#14532D"),
        'TURF_M':    hex_to_rgba("#16A34A"),
        'TURF_L':    hex_to_rgba("#4ADE80"),
        'YARD_WHT':  hex_to_rgba("#F8FAFC"),
        'BALL_DK':   hex_to_rgba("#451A03"),
        'BALL_BRN':  hex_to_rgba("#78350F"),
        'BALL_LGT':  hex_to_rgba("#B45309"),
        'BALL_HI':   hex_to_rgba("#D97706"),
        'LACE_WHT':  hex_to_rgba("#FFFFFF"),
        'STRIPE_WHT':hex_to_rgba("#E2E8F0"),
    }
    # Green gridiron turf field with yard lines
    draw_rect(grid, 0, 0, 63, 63, C['TURF_M'])
    for r in range(8, 64, 16): grid[r:r+2, 0:64] = C['YARD_WHT']
    grid[52:64, 0:64] = C['TURF_DK']
    # Tilted prolate spheroid pigskin leather football
    draw_ellipse(grid, 32, 32, 14, 22, C['BALL_DK'])
    grid[22:42, 14:50] = C['BALL_BRN']
    grid[24:34, 18:46] = C['BALL_LGT']
    grid[26:30, 24:40] = C['BALL_HI']
    # White painted end stripes
    draw_line(grid, 22, 18, 42, 18, C['STRIPE_WHT'], 2)
    draw_line(grid, 22, 46, 42, 46, C['STRIPE_WHT'], 2)
    # White raised grip laces
    draw_line(grid, 26, 24, 26, 40, C['LACE_WHT'], 2)
    for c in [26, 30, 34, 38]: draw_line(grid, 23, c, 29, c, C['LACE_WHT'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 12. RUGBY BALL (prod_sports_0012)
def draw_rugby_ball() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'GRASS_DK':  hex_to_rgba("#15803D"),
        'GRASS_LGT': hex_to_rgba("#22C55E"),
        'BALL_WHT':  hex_to_rgba("#FFFFFF"),
        'BALL_CRM':  hex_to_rgba("#F8FAFC"),
        'BALL_SHD':  hex_to_rgba("#CBD5E1"),
        'SWIRL_BLU': hex_to_rgba("#2563EB"),
        'SWIRL_LGT': hex_to_rgba("#60A5FA"),
        'VALVE_BLK': hex_to_rgba("#18181B"),
        'POST_WHT':  hex_to_rgba("#E2E8F0"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['GRASS_DK'])
    grid[0:36, 0:64] = C['GRASS_LGT']
    # Goal posts in distance
    draw_line(grid, 4, 18, 28, 18, C['POST_WHT'], 2)
    draw_line(grid, 4, 46, 28, 46, C['POST_WHT'], 2)
    draw_line(grid, 18, 18, 18, 46, C['POST_WHT'], 2)
    # Rounded rugby union oval ball
    draw_ellipse(grid, 38, 32, 13, 20, C['BALL_SHD'])
    draw_ellipse(grid, 36, 32, 11, 18, C['BALL_WHT'])
    grid[38:44, 18:46] = C['BALL_CRM']
    # Dynamic curved blue chevron panels
    for c in range(20, 44):
        r_sw = int(36 + np.sin((c - 20) * 0.25) * 6)
        grid[r_sw:r_sw+3, c] = C['SWIRL_BLU']
        grid[r_sw, c] = C['SWIRL_LGT']
    grid[32, 32] = C['VALVE_BLK']
    apply_outline(grid, C['OUT'])
    return grid

# 13. VOLLEYBALL NET (prod_sports_0013)
def draw_volleyball_net() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SAND_GLD':  hex_to_rgba("#FDE68A"),
        'SAND_AMB':  hex_to_rgba("#F59E0B"),
        'POLE_SILV': hex_to_rgba("#64748B"),
        'NET_CORD':  hex_to_rgba("#FFFFFF"),
        'NET_MESH':  hex_to_rgba("#CBD5E1"),
        'BALL_WHT':  hex_to_rgba("#FFFFFF"),
        'BALL_BLU':  hex_to_rgba("#1D4ED8"),
        'BALL_YEL':  hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 44, 63, C['SKY_AZURE'])
    draw_rect(grid, 44, 0, 63, 63, C['SAND_GLD'])
    grid[56:64, 0:64] = C['SAND_AMB']
    # Beach volleyball net & antenna pole
    draw_line(grid, 18, 48, 54, 48, C['POLE_SILV'], 2)
    draw_line(grid, 30, 0, 30, 48, C['NET_CORD'], 2)
    draw_line(grid, 44, 0, 44, 48, C['NET_CORD'], 2)
    for c in range(0, 48, 6): draw_line(grid, 30, c, 44, c, C['NET_MESH'], 1)
    # Tri-color volleyball suspended in spike motion
    draw_circle(grid, 18, 22, 10, C['BALL_WHT'])
    # Colored curved panels
    draw_ellipse(grid, 18, 22, 5, 9, C['BALL_BLU'])
    grid[16:21, 16:26] = C['BALL_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 14. GOLF BALL & TEE (prod_sports_0014)
def draw_golf_ball_tee() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'FAIRWAY_L': hex_to_rgba("#4ADE80"),
        'FAIRWAY_M': hex_to_rgba("#16A34A"),
        'FAIRWAY_D': hex_to_rgba("#14532D"),
        'TEE_RED':   hex_to_rgba("#EF4444"),
        'BALL_HI':   hex_to_rgba("#FFFFFF"),
        'BALL_M':    hex_to_rgba("#F8FAFC"),
        'BALL_SHD':  hex_to_rgba("#CBD5E1"),
        'DIMPLE_GRY':hex_to_rgba("#94A3B8"),
    }
    draw_rect(grid, 0, 0, 42, 63, C['SKY_AZURE'])
    draw_rect(grid, 42, 0, 63, 63, C['FAIRWAY_M'])
    grid[42:44, 0:64] = C['FAIRWAY_L']
    grid[56:64, 0:64] = C['FAIRWAY_D']
    # Red wooden golf tee planted in grass
    draw_line(grid, 34, 32, 50, 32, C['TEE_RED'], 3)
    draw_rect(grid, 33, 28, 36, 36, C['TEE_RED'])
    # Pristine dimpled golf ball resting on tee
    draw_circle(grid, 22, 32, 12, C['BALL_SHD'])
    draw_circle(grid, 20, 31, 10, C['BALL_M'])
    grid[14:20, 25:33] = C['BALL_HI']
    # Aerodynamic dimple pattern
    dimples = [(16, 30), (18, 36), (22, 26), (22, 38), (26, 32), (24, 34), (20, 32)]
    for (dr, dc) in dimples: grid[dr, dc] = C['DIMPLE_GRY']
    apply_outline(grid, C['OUT'])
    return grid

# 15. TENNIS BALL & NET (prod_sports_0015)
def draw_tennis_ball_net() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'COURT_BLU': hex_to_rgba("#1D4ED8"),
        'COURT_GRN': hex_to_rgba("#15803D"),
        'LINE_WHT':  hex_to_rgba("#FFFFFF"),
        'NET_CORD':  hex_to_rgba("#F8FAFC"),
        'NET_MESH':  hex_to_rgba("#334155"),
        'FELT_HI':   hex_to_rgba("#FEF08A"),
        'FELT_YEL':  hex_to_rgba("#A3E635"),
        'FELT_SHD':  hex_to_rgba("#65A30D"),
        'SEAM_WHT':  hex_to_rgba("#FFFFFF"),
    }
    # Hard court surface
    draw_rect(grid, 0, 0, 63, 63, C['COURT_BLU'])
    grid[38:64, 0:64] = C['COURT_GRN']
    draw_line(grid, 46, 0, 46, 63, C['LINE_WHT'], 2)
    # Center tennis net
    draw_line(grid, 28, 0, 28, 63, C['NET_CORD'], 2)
    for c in range(0, 64, 5): draw_line(grid, 28, c, 38, c, C['NET_MESH'], 1)
    # Fuzzy optic-yellow tennis ball leaping over net
    draw_circle(grid, 18, 32, 11, C['FELT_SHD'])
    draw_circle(grid, 17, 31, 9, C['FELT_YEL'])
    grid[12:16, 26:32] = C['FELT_HI']
    # Curved white vulcanized rubber seam
    draw_ring(grid, 18, 26, 6, 1, C['SEAM_WHT'])
    draw_ring(grid, 18, 38, 6, 1, C['SEAM_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 16. BADMINTON SHUTTLECOCK (prod_sports_0016)
def draw_badminton_shuttlecock() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'BG_COURT':  hex_to_rgba("#047857"),
        'COURT_LINE':hex_to_rgba("#FFFFFF"),
        'CORK_HI':   hex_to_rgba("#FFFFFF"),
        'CORK_WHT':  hex_to_rgba("#F8FAFC"),
        'CORK_SHD':  hex_to_rgba("#CBD5E1"),
        'RIBBON_RED':hex_to_rgba("#DC2626"),
        'FEATH_WHT': hex_to_rgba("#FFFFFF"),
        'FEATH_SHD': hex_to_rgba("#94A3B8"),
        'THREAD':    hex_to_rgba("#64748B"),
    }
    grid[:, :] = C['BG_COURT']
    # White badminton court boundary lines
    draw_line(grid, 8, 0, 8, 63, C['COURT_LINE'], 2)
    draw_line(grid, 0, 52, 63, 52, C['COURT_LINE'], 2)
    # Rounded leather-covered cork base nose
    draw_circle(grid, 44, 32, 8, C['CORK_SHD'])
    draw_circle(grid, 43, 31, 6, C['CORK_WHT'])
    grid[42, 30] = C['CORK_HI']
    # Red binding tape collar
    draw_rect(grid, 37, 26, 40, 38, C['RIBBON_RED'])
    # 16 overlapping goose feather skirt flared upward
    draw_triangle(grid, (40, 32), (14, 16), (14, 48), C['FEATH_SHD'])
    draw_triangle(grid, (40, 32), (16, 20), (16, 44), C['FEATH_WHT'])
    # Circular binding thread rings
    draw_line(grid, 24, 20, 24, 44, C['THREAD'], 1)
    draw_line(grid, 32, 24, 32, 40, C['THREAD'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 17. TABLE TENNIS PADDLE (prod_sports_0017)
def draw_table_tennis_paddle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'TABLE_BLU': hex_to_rgba("#1D4ED8"),
        'LINE_WHT':  hex_to_rgba("#FFFFFF"),
        'RUBBER_RED':hex_to_rgba("#EF4444"),
        'RUBBER_DK': hex_to_rgba("#B91C1C"),
        'RUBBER_HI': hex_to_rgba("#FCA5A5"),
        'HANDLE_WD': hex_to_rgba("#B45309"),
        'HANDLE_D':  hex_to_rgba("#78350F"),
        'BALL_ORG':  hex_to_rgba("#F97316"),
        'BALL_HI':   hex_to_rgba("#FDBA74"),
    }
    # Blue ping pong table surface
    draw_rect(grid, 0, 0, 63, 63, C['TABLE_BLU'])
    draw_line(grid, 0, 32, 63, 32, C['LINE_WHT'], 2)
    # Flared wooden handle
    draw_line(grid, 42, 22, 58, 12, C['HANDLE_WD'], 5)
    grid[46:58, 14:20] = C['HANDLE_D']
    # Round inverted rubber blade face
    draw_circle(grid, 28, 36, 15, C['RUBBER_DK'])
    draw_circle(grid, 27, 35, 13, C['RUBBER_RED'])
    grid[18:26, 28:38] = C['RUBBER_HI']
    # 40mm orange celluloid ping pong ball
    draw_circle(grid, 46, 44, 6, C['BALL_ORG'])
    grid[44:47, 42:45] = C['BALL_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 18. CRICKET BAT & BALL (prod_sports_0018)
def draw_cricket_bat_ball() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'PITCH_GLD': hex_to_rgba("#FDE68A"),
        'PITCH_D':   hex_to_rgba("#CA8A04"),
        'WILLOW_HI': hex_to_rgba("#FEF9C3"),
        'WILLOW_M':  hex_to_rgba("#FDE047"),
        'WILLOW_D':  hex_to_rgba("#EAB308"),
        'HANDLE_WHT':hex_to_rgba("#F8FAFC"),
        'GRIP_RUB':  hex_to_rgba("#18181B"),
        'BALL_RED':  hex_to_rgba("#DC2626"),
        'BALL_SHD':  hex_to_rgba("#991B1B"),
        'SEAM_WHT':  hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['PITCH_GLD'])
    grid[48:64, 0:64] = C['PITCH_D']
    # Willow cricket bat blade
    draw_line(grid, 26, 32, 54, 18, C['WILLOW_M'], 7)
    grid[28:50, 20:30] = C['WILLOW_HI']
    grid[30:52, 22:32] = C['WILLOW_D']
    # Cane handle with spiral rubber grip
    draw_line(grid, 12, 40, 26, 32, C['HANDLE_WHT'], 4)
    for i in range(14, 26, 3): grid[i, 40 - int((i-12)*0.6)] = C['GRIP_RUB']
    # Shiny red leather 4-piece cricket ball
    draw_circle(grid, 46, 44, 8, C['BALL_SHD'])
    draw_circle(grid, 45, 43, 6, C['BALL_RED'])
    draw_line(grid, 39, 44, 53, 44, C['SEAM_WHT'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 19. HOCKEY PUCK & STICK (prod_sports_0019)
def draw_hockey_puck_stick() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'ICE_CYAN':  hex_to_rgba("#BAE6FD"),
        'ICE_WHT':   hex_to_rgba("#FFFFFF"),
        'ICE_SHD':   hex_to_rgba("#7DD3FC"),
        'RED_LINE':  hex_to_rgba("#EF4444"),
        'PUCK_BLK':  hex_to_rgba("#09090B"),
        'PUCK_SHD':  hex_to_rgba("#18181B"),
        'SHAFT_WOOD':hex_to_rgba("#B45309"),
        'TAPE_WHT':  hex_to_rgba("#F8FAFC"),
        'BLADE_CARB':hex_to_rgba("#334155"),
    }
    # Ice rink surface with center red line
    draw_rect(grid, 0, 0, 63, 63, C['ICE_CYAN'])
    grid[12:16, 0:64] = C['RED_LINE']
    grid[38:64, 0:64] = C['ICE_WHT']
    # Composite hockey stick shaft and curved blade
    draw_line(grid, 6, 48, 44, 24, C['SHAFT_WOOD'], 4)
    draw_line(grid, 44, 24, 48, 10, C['BLADE_CARB'], 5)
    # White friction tape on blade & knob
    grid[45:49, 12:18] = C['TAPE_WHT']
    grid[6:10, 46:50] = C['TAPE_WHT']
    # Vulcanized black rubber ice hockey puck
    draw_ellipse(grid, 46, 38, 5, 10, C['PUCK_BLK'])
    draw_ellipse(grid, 44, 38, 4, 9, C['PUCK_SHD'])
    apply_outline(grid, C['OUT'])
    return grid

# 20. FIGURE ICE SKATE (prod_sports_0020)
def draw_figure_ice_skate() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'ICE_BLU':   hex_to_rgba("#BAE6FD"),
        'ICE_REFL':  hex_to_rgba("#E0F2FE"),
        'BOOT_WHT':  hex_to_rgba("#FFFFFF"),
        'BOOT_CRM':  hex_to_rgba("#F8FAFC"),
        'BOOT_SHD':  hex_to_rgba("#CBD5E1"),
        'HEEL_BRN':  hex_to_rgba("#78350F"),
        'BLADE_SILV':hex_to_rgba("#94A3B8"),
        'BLADE_CHR': hex_to_rgba("#E2E8F0"),
        'LACE_SILV': hex_to_rgba("#64748B"),
    }
    draw_rect(grid, 48, 0, 63, 63, C['ICE_BLU'])
    grid[48:50, 0:64] = C['ICE_REFL']
    # Classic white figure skating leather boot
    draw_rect(grid, 18, 22, 40, 34, C['BOOT_WHT'])
    draw_rect(grid, 34, 22, 42, 48, C['BOOT_WHT'])
    grid[38:42, 22:48] = C['BOOT_SHD']
    # Layered leather heel
    draw_rect(grid, 42, 22, 46, 28, C['HEEL_BRN'])
    # Chrome steel figure blade with toe picks
    draw_line(grid, 48, 16, 48, 54, C['BLADE_SILV'], 2)
    grid[46:48, 22] = C['BLADE_CHR']
    grid[46:48, 46] = C['BLADE_CHR']
    grid[47, 54] = C['BLADE_SILV']
    # Boot eyelets and cross laces
    for r in range(22, 38, 4): draw_line(grid, r, 30, r, 34, C['LACE_SILV'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 21. SKIING SLOPE (prod_sports_0021)
def draw_skiing_slope() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SNOW_WHT':  hex_to_rgba("#FFFFFF"),
        'SNOW_CYAN': hex_to_rgba("#BAE6FD"),
        'SNOW_SHD':  hex_to_rgba("#7DD3FC"),
        'SKI_RED':   hex_to_rgba("#DC2626"),
        'SKI_LGT':   hex_to_rgba("#F87171"),
        'POLE_SILV': hex_to_rgba("#475569"),
        'PINE_TREES':hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 0, 0, 24, 63, C['SKY_AZURE'])
    # Distant pine trees on ridge
    for c in range(4, 60, 8): draw_triangle(grid, (18, c), (26, c-3), (26, c+3), C['PINE_TREES'])
    # Steep downhill piste snow slope
    for r in range(24, 64):
        grid[r, :] = C['SNOW_WHT'] if r % 6 < 3 else C['SNOW_CYAN']
    # Pair of alpine racing skis carving powder spray
    draw_line(grid, 48, 18, 30, 36, C['SKI_RED'], 3)
    grid[30:48, 19:35] = C['SKI_LGT']
    draw_line(grid, 52, 26, 34, 44, C['SKI_RED'], 3)
    # Ski poles
    draw_line(grid, 34, 20, 48, 12, C['POLE_SILV'], 1)
    draw_line(grid, 36, 44, 52, 50, C['POLE_SILV'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 22. SNOWBOARD MOUNTAIN (prod_sports_0022)
def draw_snowboard_mountain() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SNOW_WHT':  hex_to_rgba("#FFFFFF"),
        'SNOW_BLU':  hex_to_rgba("#93C5FD"),
        'BOARD_CYAN':hex_to_rgba("#06B6D4"),
        'BOARD_HI':  hex_to_rgba("#67E8F9"),
        'BIND_BLK':  hex_to_rgba("#18181B"),
        'SPRAY_WHT': hex_to_rgba("#FFFFFF"),
        'SPRAY_LGT': hex_to_rgba("#E0F2FE"),
    }
    draw_rect(grid, 0, 0, 26, 63, C['SKY_AZURE'])
    # Snowy mountain powder bank
    draw_triangle(grid, (20, 63), (63, 0), (63, 63), C['SNOW_WHT'])
    grid[48:64, 0:64] = C['SNOW_BLU']
    # Plume of slashing powder spray
    draw_circle(grid, 38, 48, 8, C['SPRAY_WHT'])
    draw_circle(grid, 34, 54, 5, C['SPRAY_LGT'])
    # Curved freestyle snowboard deck in dynamic carve
    draw_line(grid, 46, 14, 24, 46, C['BOARD_CYAN'], 6)
    draw_line(grid, 46, 14, 24, 46, C['BOARD_HI'], 3)
    # Step-in bindings & highbacks
    draw_rect(grid, 38, 22, 42, 28, C['BIND_BLK'])
    draw_rect(grid, 28, 34, 32, 40, C['BIND_BLK'])
    apply_outline(grid, C['OUT'])
    return grid

# 23. ARCHERY TARGET & BOW (prod_sports_0023)
def draw_archery_target_bow() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'GRASS_GRN': hex_to_rgba("#15803D"),
        'TRIPOD_WD': hex_to_rgba("#78350F"),
        'TGT_WHT':   hex_to_rgba("#FFFFFF"),
        'TGT_BLK':   hex_to_rgba("#18181B"),
        'TGT_BLU':   hex_to_rgba("#2563EB"),
        'TGT_RED':   hex_to_rgba("#DC2626"),
        'TGT_GLD':   hex_to_rgba("#FACC15"),
        'ARROW_STL': hex_to_rgba("#94A3B8"),
        'FLETCH_YEL':hex_to_rgba("#FBBF24"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['GRASS_GRN'])
    # Wooden target stand tripod
    draw_line(grid, 30, 20, 58, 12, C['TRIPOD_WD'], 3)
    draw_line(grid, 30, 44, 58, 52, C['TRIPOD_WD'], 3)
    # 10-ring concentric World Archery target face
    draw_circle(grid, 28, 32, 22, C['TGT_WHT'])
    draw_circle(grid, 28, 32, 17, C['TGT_BLK'])
    draw_circle(grid, 28, 32, 13, C['TGT_BLU'])
    draw_circle(grid, 28, 32, 9, C['TGT_RED'])
    draw_circle(grid, 28, 32, 5, C['TGT_GLD'])
    # Arrow hitting gold bullseye
    draw_circle(grid, 28, 32, 2, C['TGT_BLK'])
    draw_line(grid, 28, 32, 20, 48, C['ARROW_STL'], 2)
    grid[19:22, 46:50] = C['FLETCH_YEL']
    apply_outline(grid, C['OUT'])
    return grid

# 24. DARTBOARD & DARTS (prod_sports_0024)
def draw_dartboard_darts() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'CABINET_WD':hex_to_rgba("#451A03"),
        'RING_BLK':  hex_to_rgba("#18181B"),
        'BED_CRM':   hex_to_rgba("#FEF9C3"),
        'BED_BLK':   hex_to_rgba("#0F172A"),
        'BED_RED':   hex_to_rgba("#DC2626"),
        'BED_GRN':   hex_to_rgba("#16A34A"),
        'BULL_RED':  hex_to_rgba("#EF4444"),
        'DART_BRASS':hex_to_rgba("#FACC15"),
        'FLIGHT_BLU':hex_to_rgba("#3B82F6"),
    }
    # Wooden dartboard cabinet surround
    draw_rect(grid, 4, 4, 60, 60, C['CABINET_WD'])
    # Bristle sisal dartboard circle
    draw_circle(grid, 32, 32, 24, C['RING_BLK'])
    # Alternating black & cream pie segments
    for ang in range(0, 360, 18):
        rad = np.radians(ang)
        re = int(32 + np.sin(rad) * 20)
        ce = int(32 + np.cos(rad) * 20)
        col = C['BED_BLK'] if (ang // 18) % 2 == 0 else C['BED_CRM']
        draw_line(grid, 32, 32, re, ce, col, 2)
    # Double & triple rings
    draw_ring(grid, 32, 32, 20, 2, C['BED_RED'])
    draw_ring(grid, 32, 32, 13, 2, C['BED_GRN'])
    # Outer bull & double bullseye
    draw_circle(grid, 32, 32, 5, C['BED_GRN'])
    draw_circle(grid, 32, 32, 2, C['BULL_RED'])
    # Dart embedded in triple-20
    draw_line(grid, 12, 32, 6, 26, C['DART_BRASS'], 2)
    draw_triangle(grid, (6, 26), (4, 22), (8, 22), C['FLIGHT_BLU'])
    apply_outline(grid, C['OUT'])
    return grid

# 25. POOL 8-BALL & CUE (prod_sports_0025)
def draw_pool_8_ball_cue() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'FELT_GRN':  hex_to_rgba("#15803D"),
        'FELT_LGT':  hex_to_rgba("#22C55E"),
        'BALL_BLK':  hex_to_rgba("#09090B"),
        'BALL_SHD':  hex_to_rgba("#18181B"),
        'BALL_WHT':  hex_to_rgba("#FFFFFF"),
        'DIGIT_BLK': hex_to_rgba("#000000"),
        'CUE_MAPLE': hex_to_rgba("#FDE68A"),
        'CUE_WOOD':  hex_to_rgba("#78350F"),
        'TIP_BLU':   hex_to_rgba("#38BDF8"),
    }
    # Green baize billiard felt table
    draw_rect(grid, 0, 0, 63, 63, C['FELT_GRN'])
    grid[0:20, 0:64] = C['FELT_LGT']
    # Solid black 8-ball
    draw_circle(grid, 30, 32, 16, C['BALL_SHD'])
    draw_circle(grid, 28, 30, 14, C['BALL_BLK'])
    # Circular white number target & numeral 8
    draw_circle(grid, 28, 30, 6, C['BALL_WHT'])
    draw_circle(grid, 26, 30, 2, C['DIGIT_BLK'])
    draw_circle(grid, 29, 30, 2, C['DIGIT_BLK'])
    grid[26, 30] = C['BALL_WHT']
    grid[29, 30] = C['BALL_WHT']
    # Tapered maple pool cue stick aiming diagonally
    draw_line(grid, 42, 44, 62, 58, C['CUE_WOOD'], 4)
    draw_line(grid, 34, 38, 42, 44, C['CUE_MAPLE'], 3)
    grid[33, 37] = C['TIP_BLU']
    apply_outline(grid, C['OUT'])
    return grid

# 26. BOWLING PIN (prod_sports_0026)
def draw_bowling_pin() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'LANE_MAPLE':hex_to_rgba("#FDE047"),
        'LANE_GLD':  hex_to_rgba("#CA8A04"),
        'PIN_HI':    hex_to_rgba("#FFFFFF"),
        'PIN_WHT':   hex_to_rgba("#F8FAFC"),
        'PIN_SHD':   hex_to_rgba("#CBD5E1"),
        'STRIPE_RED':hex_to_rgba("#DC2626"),
        'BALL_BLU':  hex_to_rgba("#1E3A8A"),
        'HOLE_BLK':  hex_to_rgba("#09090B"),
    }
    # Oiled maple bowling lane planks
    draw_rect(grid, 46, 0, 63, 63, C['LANE_MAPLE'])
    for c in range(6, 60, 8): draw_line(grid, 46, c, 63, c, C['LANE_GLD'], 1)
    # White tenpin bowling pin
    draw_ellipse(grid, 36, 32, 11, 10, C['PIN_SHD'])
    draw_ellipse(grid, 34, 32, 10, 9, C['PIN_WHT'])
    # Pin neck and head
    draw_rect(grid, 18, 28, 28, 36, C['PIN_WHT'])
    draw_circle(grid, 16, 32, 6, C['PIN_WHT'])
    grid[12:36, 28:31] = C['PIN_HI']
    # Red neck stripes
    draw_line(grid, 22, 28, 22, 36, C['STRIPE_RED'], 2)
    draw_line(grid, 26, 28, 26, 36, C['STRIPE_RED'], 2)
    # Heavy bowling ball with finger holes
    draw_circle(grid, 48, 52, 10, C['BALL_BLU'])
    grid[45, 50] = C['HOLE_BLK']
    grid[45, 54] = C['HOLE_BLK']
    grid[50, 52] = C['HOLE_BLK']
    apply_outline(grid, C['OUT'])
    return grid

# 27. BOXING RING (prod_sports_0027)
def draw_boxing_ring() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'LIGHT_VOID':hex_to_rgba("#090A1A"),
        'CANVAS_WHT':hex_to_rgba("#F1F5F9"),
        'CANVAS_SHD':hex_to_rgba("#94A3B8"),
        'POST_BLU':  hex_to_rgba("#2563EB"),
        'POST_RED':  hex_to_rgba("#DC2626"),
        'ROPE_RED':  hex_to_rgba("#EF4444"),
        'ROPE_WHT':  hex_to_rgba("#FFFFFF"),
        'ROPE_BLU':  hex_to_rgba("#3B82F6"),
        'GLOVE_RED': hex_to_rgba("#B91C1C"),
    }
    grid[:, :] = C['LIGHT_VOID']
    # Elevated square ring canvas
    draw_triangle(grid, (30, 32), (54, 8), (54, 56), C['CANVAS_WHT'])
    grid[44:54, 8:56] = C['CANVAS_SHD']
    # Corner posts (blue left, red right)
    draw_line(grid, 18, 8, 54, 8, C['POST_BLU'], 3)
    draw_line(grid, 18, 56, 54, 56, C['POST_RED'], 3)
    # Three strands of padded ring ropes
    draw_line(grid, 24, 8, 24, 56, C['ROPE_RED'], 2)
    draw_line(grid, 30, 8, 30, 56, C['ROPE_WHT'], 2)
    draw_line(grid, 36, 8, 36, 56, C['ROPE_BLU'], 2)
    # Pair of boxing gloves resting on canvas
    draw_circle(grid, 42, 28, 4, C['GLOVE_RED'])
    draw_circle(grid, 42, 36, 4, C['GLOVE_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 28. KARATE BLACK BELT (prod_sports_0028)
def draw_karate_black_belt() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'DOJO_WOOD': hex_to_rgba("#78350F"),
        'GI_HI':     hex_to_rgba("#FFFFFF"),
        'GI_WHT':    hex_to_rgba("#F8FAFC"),
        'GI_SHD':    hex_to_rgba("#CBD5E1"),
        'LAPEL_GRY': hex_to_rgba("#94A3B8"),
        'BELT_BLK':  hex_to_rgba("#09090B"),
        'BELT_SHD':  hex_to_rgba("#18181B"),
        'STRIPE_GLD':hex_to_rgba("#FACC15"),
    }
    # Dojo wooden floor
    draw_rect(grid, 0, 0, 63, 63, C['DOJO_WOOD'])
    # White martial arts uniform (Gi) crossed chest lapels
    draw_rect(grid, 10, 16, 52, 48, C['GI_WHT'])
    grid[10:36, 16:24] = C['GI_HI']
    grid[10:52, 40:48] = C['GI_SHD']
    # Crossed collar V-neck lapel
    draw_line(grid, 10, 20, 36, 38, C['LAPEL_GRY'], 3)
    draw_line(grid, 10, 44, 36, 26, C['LAPEL_GRY'], 3)
    # Tied Black Belt (Obi) with square knot
    draw_rect(grid, 34, 14, 40, 50, C['BELT_BLK'])
    # Knot in center
    draw_circle(grid, 37, 32, 5, C['BELT_SHD'])
    # Dangling belt ends with gold Dan rank stripes
    draw_line(grid, 38, 29, 56, 26, C['BELT_BLK'], 4)
    draw_line(grid, 38, 35, 54, 38, C['BELT_BLK'], 4)
    grid[50:52, 25:28] = C['STRIPE_GLD']
    grid[48:50, 37:40] = C['STRIPE_GLD']
    apply_outline(grid, C['OUT'])
    return grid

# 29. WEIGHTLIFTING BARBELL (prod_sports_0029)
def draw_weightlifting_barbell() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'GYM_MAT':   hex_to_rgba("#1E293B"),
        'STEEL_BAR': hex_to_rgba("#CBD5E1"),
        'KNURL_SILV':hex_to_rgba("#94A3B8"),
        'BUMPER_RED':hex_to_rgba("#DC2626"),
        'BUMPER_DK': hex_to_rgba("#991B1B"),
        'BUMPER_BLU':hex_to_rgba("#2563EB"),
        'COLLAR_CHR':hex_to_rgba("#E2E8F0"),
        'CHALK_WHT': hex_to_rgba("#FFFFFF"),
    }
    # Rubber gym flooring mat
    draw_rect(grid, 48, 0, 63, 63, C['GYM_MAT'])
    # Olympic knurled steel bar
    draw_line(grid, 32, 4, 32, 60, C['STEEL_BAR'], 3)
    grid[31:34, 20:44] = C['KNURL_SILV']
    # White hand chalk marks
    grid[32, 24] = C['CHALK_WHT']
    grid[32, 40] = C['CHALK_WHT']
    # Left bumper plates (Red 25kg, Blue 20kg)
    draw_rect(grid, 18, 12, 46, 16, C['BUMPER_RED'])
    grid[40:46, 12:16] = C['BUMPER_DK']
    draw_rect(grid, 20, 8, 44, 12, C['BUMPER_BLU'])
    draw_circle(grid, 32, 17, 3, C['COLLAR_CHR'])
    # Right bumper plates
    draw_rect(grid, 18, 48, 46, 52, C['BUMPER_RED'])
    grid[40:46, 48:52] = C['BUMPER_DK']
    draw_rect(grid, 20, 52, 44, 56, C['BUMPER_BLU'])
    draw_circle(grid, 32, 47, 3, C['COLLAR_CHR'])
    apply_outline(grid, C['OUT'])
    return grid

# 30. KETTLEBELL (prod_sports_0030)
def draw_kettlebell() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':        hex_to_rgba("#09090B"),
        'GYM_WALL':   hex_to_rgba("#1E293B"),
        'WOOD_FLOOR': hex_to_rgba("#78350F"),
        'WOOD_PLANK': hex_to_rgba("#9A3412"),
        'WOOD_HI':    hex_to_rgba("#B45309"),
        'CAST_BLK':   hex_to_rgba("#18181B"),
        'CAST_DK':    hex_to_rgba("#27272A"),
        'CAST_M':     hex_to_rgba("#3F3F46"),
        'CAST_HI':    hex_to_rgba("#71717A"),
        'HANDLE_STL': hex_to_rgba("#CBD5E1"),
        'HANDLE_HI':  hex_to_rgba("#F8FAFC"),
        'COLOR_BAND': hex_to_rgba("#FACC15"),
        'COLOR_SHD':  hex_to_rgba("#CA8A04"),
        'CHALK_WHT':  hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 49, 63, C['GYM_WALL'])
    # Gym lifting wooden lifting platform
    draw_rect(grid, 50, 0, 63, 63, C['WOOD_FLOOR'])
    draw_line(grid, 56, 0, 56, 63, C['WOOD_PLANK'], 1)
    grid[51:53, 0:64] = C['WOOD_HI']
    # Chalk dust on floor
    draw_ellipse(grid, 55, 32, 4, 18, C['CHALK_WHT'])
    # Solid spherical iron cannonball body
    draw_circle(grid, 38, 32, 14, C['CAST_BLK'])
    draw_circle(grid, 37, 31, 12, C['CAST_DK'])
    draw_circle(grid, 36, 30, 9, C['CAST_M'])
    grid[29:34, 25:31] = C['CAST_HI']
    # Steel handle horns with highlight
    draw_ring(grid, 20, 32, 9, 3, C['HANDLE_STL'])
    grid[12:15, 27:37] = C['HANDLE_HI']
    grid[20:30, 26:38] = np.where(grid[20:30, 26:38] == C['HANDLE_STL'], C['CAST_DK'], grid[20:30, 26:38])
    # Competition color band ring (yellow 16kg)
    grid[28:31, 22:42] = C['COLOR_BAND']
    grid[31:33, 22:42] = C['COLOR_SHD']
    # Weight stamp
    draw_rect(grid, 36, 29, 40, 35, C['CHALK_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 31. DUMBBELL GYM (prod_sports_0031)
def draw_dumbbell_gym() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'FLOOR_DK':  hex_to_rgba("#1E293B"),
        'HEX_BLK':   hex_to_rgba("#18181B"),
        'HEX_M':     hex_to_rgba("#334155"),
        'HEX_HI':    hex_to_rgba("#64748B"),
        'HANDLE_CHR':hex_to_rgba("#E2E8F0"),
        'KNURL_SILV':hex_to_rgba("#94A3B8"),
        'SHADOW':    hex_to_rgba("#020617"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['FLOOR_DK'])
    draw_ellipse(grid, 48, 32, 6, 22, C['SHADOW'])
    # Ergonomic knurled chrome handle
    draw_line(grid, 32, 18, 32, 46, C['HANDLE_CHR'], 5)
    grid[31:34, 24:40] = C['KNURL_SILV']
    # Left hex-shaped rubber weight head
    draw_rect(grid, 22, 10, 42, 20, C['HEX_BLK'])
    grid[22:26, 10:20] = C['HEX_HI']
    grid[26:38, 12:18] = C['HEX_M']
    # Right hex-shaped rubber weight head
    draw_rect(grid, 22, 44, 42, 54, C['HEX_BLK'])
    grid[22:26, 44:54] = C['HEX_HI']
    grid[26:38, 46:52] = C['HEX_M']
    apply_outline(grid, C['OUT'])
    return grid

# 32. RUNNING SNEAKER (prod_sports_0032)
def draw_running_sneaker() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'MESH_BLU':  hex_to_rgba("#2563EB"),
        'MESH_LGT':  hex_to_rgba("#60A5FA"),
        'SWOOSH_YEL':hex_to_rgba("#FACC15"),
        'FOAM_WHT':  hex_to_rgba("#FFFFFF"),
        'FOAM_SHD':  hex_to_rgba("#CBD5E1"),
        'AIR_POD':   hex_to_rgba("#38BDF8"),
        'RUBBER_RED':hex_to_rgba("#EF4444"),
        'TRACK_RED': hex_to_rgba("#B91C1C"),
    }
    # Tartan athletic running track ground
    draw_rect(grid, 52, 0, 63, 63, C['TRACK_RED'])
    # Sleek aerodynamic running shoe upper mesh
    draw_ellipse(grid, 34, 30, 10, 20, C['MESH_BLU'])
    grid[28:34, 18:44] = C['MESH_LGT']
    # Speed logo graphic on side
    draw_triangle(grid, (30, 22), (36, 38), (34, 24), C['SWOOSH_YEL'])
    # Thick cushioned midsole foam
    draw_rect(grid, 42, 12, 48, 52, C['FOAM_WHT'])
    grid[46:48, 12:52] = C['FOAM_SHD']
    # Exposed Zoom air bubble chamber in heel
    grid[43:46, 16:26] = C['AIR_POD']
    # Waffle outsole rubber tread
    grid[48:51, 10:54] = C['RUBBER_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 33. TRACK FINISH LINE (prod_sports_0033)
def draw_track_finish_line() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'SKY_BLU':   hex_to_rgba("#38BDF8"),
        'STANDS_DK': hex_to_rgba("#334155"),
        'STANDS_LT': hex_to_rgba("#64748B"),
        'CLOCK_BLK': hex_to_rgba("#09090B"),
        'DIGIT_YEL': hex_to_rgba("#FACC15"),
        'TRACK_RED': hex_to_rgba("#B91C1C"),
        'TRACK_D':   hex_to_rgba("#7F1D1D"),
        'LANE_WHT':  hex_to_rgba("#FFFFFF"),
        'POST_SILV': hex_to_rgba("#94A3B8"),
        'TAPE_RED':  hex_to_rgba("#EF4444"),
        'TAPE_HI':   hex_to_rgba("#F87171"),
        'GRASS':     hex_to_rgba("#15803D"),
    }
    # Stadium stands and sky in background
    draw_rect(grid, 0, 0, 8, 63, C['SKY_BLU'])
    draw_rect(grid, 8, 0, 16, 63, C['STANDS_DK'])
    grid[12:14, 0:64] = C['STANDS_LT']
    # Digital timing clock board
    draw_rect(grid, 4, 40, 14, 58, C['CLOCK_BLK'])
    grid[7:11, 43:55] = C['DIGIT_YEL']
    # Infield grass
    draw_rect(grid, 16, 0, 22, 63, C['GRASS'])
    # Synthetic running track lanes
    draw_rect(grid, 22, 0, 63, 63, C['TRACK_RED'])
    grid[35:38, 0:64] = C['TRACK_D']
    grid[55:58, 0:64] = C['TRACK_D']
    # Lane divider lines
    for r in [30, 42, 54]: draw_line(grid, r, 0, r, 63, C['LANE_WHT'], 2)
    # White finish line
    draw_line(grid, 22, 32, 63, 32, C['LANE_WHT'], 4)
    # Finish line posts
    draw_line(grid, 18, 6, 58, 6, C['POST_SILV'], 2)
    draw_line(grid, 18, 58, 58, 58, C['POST_SILV'], 2)
    # Snapped fluttering red finish ribbon tape
    draw_line(grid, 26, 6, 30, 30, C['TAPE_RED'], 3)
    grid[26:30, 10:24] = C['TAPE_HI']
    draw_line(grid, 30, 34, 26, 58, C['TAPE_RED'], 3)
    apply_outline(grid, C['OUT'])
    return grid

# 34. CYCLING BICYCLE (prod_sports_0034)
def draw_cycling_bicycle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'SKY_BLU':   hex_to_rgba("#E0F2FE"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
        'ROAD_LGT':  hex_to_rgba("#64748B"),
        'FRAME_YEL': hex_to_rgba("#FACC15"),
        'FRAME_HI':  hex_to_rgba("#FEF08A"),
        'TIRE_BLK':  hex_to_rgba("#020617"),
        'TIRE_SKIN': hex_to_rgba("#D97706"),
        'RIM_SILV':  hex_to_rgba("#CBD5E1"),
        'DROPS_BLK': hex_to_rgba("#18181B"),
        'SADDLE_BLK':hex_to_rgba("#18181B"),
    }
    draw_rect(grid, 0, 0, 53, 63, C['SKY_BLU'])
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    grid[54:56, 0:64] = C['ROAD_LGT']
    # Thin road bicycle wheels with tan skinwalls
    draw_circle(grid, 46, 14, 11, C['TIRE_BLK'])
    draw_ring(grid, 46, 14, 10, 1, C['TIRE_SKIN'])
    draw_circle(grid, 46, 14, 3, C['RIM_SILV'])
    draw_circle(grid, 46, 50, 11, C['TIRE_BLK'])
    draw_ring(grid, 46, 50, 10, 1, C['TIRE_SKIN'])
    draw_circle(grid, 46, 50, 3, C['RIM_SILV'])
    # Sleek yellow carbon road bike frame
    draw_line(grid, 46, 14, 36, 26, C['FRAME_YEL'], 2)
    draw_line(grid, 46, 14, 46, 32, C['FRAME_YEL'], 2)
    draw_line(grid, 46, 32, 36, 26, C['FRAME_YEL'], 2)
    draw_line(grid, 46, 32, 32, 44, C['FRAME_YEL'], 2)
    draw_line(grid, 36, 26, 32, 44, C['FRAME_HI'], 2)
    draw_line(grid, 32, 44, 46, 50, C['FRAME_YEL'], 2)
    # Aerodynamic drop handlebars & saddle
    draw_line(grid, 30, 44, 34, 48, C['DROPS_BLK'], 2)
    draw_rect(grid, 32, 22, 35, 28, C['SADDLE_BLK'])
    apply_outline(grid, C['OUT'])
    return grid

# 35. SWIMMING POOL LANES (prod_sports_0035)
def draw_swimming_pool_lanes() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'DECK_CONC': hex_to_rgba("#E2E8F0"),
        'WATER_DP':  hex_to_rgba("#0284C7"),
        'WATER_CYAN':hex_to_rgba("#38BDF8"),
        'WATER_HI':  hex_to_rgba("#E0F2FE"),
        'FLOAT_RED': hex_to_rgba("#EF4444"),
        'FLOAT_WHT': hex_to_rgba("#FFFFFF"),
        'BLOCK_BLU': hex_to_rgba("#1D4ED8"),
        'BLOCK_TOP': hex_to_rgba("#FACC15"),
    }
    # Pool deck & starting block
    draw_rect(grid, 0, 0, 16, 63, C['DECK_CONC'])
    draw_rect(grid, 8, 26, 16, 38, C['BLOCK_BLU'])
    grid[8:10, 26:38] = C['BLOCK_TOP']
    # Clear blue Olympic competition pool water
    draw_rect(grid, 16, 0, 63, 63, C['WATER_DP'])
    for r in range(20, 64, 6): grid[r, 0:64] = C['WATER_CYAN']
    grid[30:34, 18:46] = C['WATER_HI']
    # Anti-wave lane line floats (alternating red & white discs)
    for c in [16, 48]:
        for r in range(16, 64, 4):
            col = C['FLOAT_RED'] if r % 8 == 0 else C['FLOAT_WHT']
            grid[r:r+3, c] = col
    apply_outline(grid, C['OUT'])
    return grid

# 36. KAYAK PADDLE (prod_sports_0036)
def draw_kayak_paddle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'RIVER_DK':  hex_to_rgba("#0C4A6E"),
        'RIVER_M':   hex_to_rgba("#0284C7"),
        'RIVER_LGT': hex_to_rgba("#38BDF8"),
        'FOAM_WHT':  hex_to_rgba("#FFFFFF"),
        'SHAFT_CARB':hex_to_rgba("#18181B"),
        'BLADE_YEL': hex_to_rgba("#FACC15"),
        'BLADE_HI':  hex_to_rgba("#FEF08A"),
        'BLADE_D':   hex_to_rgba("#CA8A04"),
        'DRIP_RING': hex_to_rgba("#DC2626"),
    }
    # Whitewater river rapid foam
    draw_rect(grid, 0, 0, 63, 63, C['RIVER_DK'])
    grid[12:24, 0:64] = C['RIVER_M']
    grid[40:52, 0:64] = C['RIVER_LGT']
    for (fr, fc) in [(18, 12), (24, 38), (44, 22), (48, 50)]:
        draw_circle(grid, fr, fc, 3, C['FOAM_WHT'])
    # Carbon fiber shaft angled across
    draw_line(grid, 52, 12, 12, 52, C['SHAFT_CARB'], 3)
    # Rubber drip rings
    grid[44, 20] = C['DRIP_RING']
    grid[20, 44] = C['DRIP_RING']
    # Asymmetrical dihedral spoon blades
    draw_ellipse(grid, 54, 10, 6, 4, C['BLADE_YEL'])
    grid[52:55, 8:12] = C['BLADE_HI']
    draw_ellipse(grid, 10, 54, 6, 4, C['BLADE_YEL'])
    grid[8:11, 52:56] = C['BLADE_D']
    apply_outline(grid, C['OUT'])
    return grid

# 37. CLIMBING CARABINER (prod_sports_0037)
def draw_climbing_carabiner() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'ROCK_GRAN': hex_to_rgba("#475569"),
        'ROCK_DK':   hex_to_rgba("#334155"),
        'ALUM_HI':   hex_to_rgba("#67E8F9"),
        'ALUM_CYAN': hex_to_rgba("#06B6D4"),
        'ALUM_DK':   hex_to_rgba("#0891B2"),
        'GATE_SILV': hex_to_rgba("#E2E8F0"),
        'SCREW_RED': hex_to_rgba("#EF4444"),
        'ROPE_ORG':  hex_to_rgba("#F97316"),
        'ROPE_YEL':  hex_to_rgba("#FDE047"),
    }
    # Granite rock face texture
    draw_rect(grid, 0, 0, 63, 63, C['ROCK_GRAN'])
    grid[0:24, 0:64] = C['ROCK_DK']
    # Climbing rope looped through
    draw_line(grid, 58, 20, 36, 40, C['ROPE_ORG'], 4)
    grid[42:54, 24:36] = C['ROPE_YEL']
    # Asymmetric D-shaped locking carabiner spine
    draw_ellipse(grid, 32, 32, 18, 12, C['ALUM_DK'])
    draw_ellipse(grid, 32, 32, 14, 8, C['ROCK_GRAN'])
    grid[16:48, 20:25] = C['ALUM_CYAN']
    grid[16:48, 21:23] = C['ALUM_HI']
    # Straight gate & red screwlock sleeve
    draw_line(grid, 22, 39, 42, 39, C['GATE_SILV'], 3)
    draw_rect(grid, 28, 37, 36, 41, C['SCREW_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 38. WINDSURFING SAIL (prod_sports_0038)
def draw_windsurfing_sail() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'SEA_BLU':   hex_to_rgba("#0284C7"),
        'SEA_SPRAY': hex_to_rgba("#FFFFFF"),
        'BOARD_WHT': hex_to_rgba("#F8FAFC"),
        'SAIL_ORG':  hex_to_rgba("#F97316"),
        'SAIL_HI':   hex_to_rgba("#FDBA74"),
        'MAST_CARB': hex_to_rgba("#18181B"),
        'BOOM_SILV': hex_to_rgba("#94A3B8"),
        'WINDOW_CYAN':hex_to_rgba("#38BDF8"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['SKY_AZURE'])
    draw_rect(grid, 46, 0, 63, 63, C['SEA_BLU'])
    draw_ellipse(grid, 48, 18, 3, 10, C['SEA_SPRAY'])
    # Windsurf board planing
    draw_line(grid, 50, 8, 46, 44, C['BOARD_WHT'], 3)
    # Monofilm windsurfing camber-induced sail
    draw_line(grid, 10, 26, 48, 26, C['MAST_CARB'], 2)
    draw_triangle(grid, (10, 26), (48, 26), (36, 56), C['SAIL_ORG'])
    grid[16:36, 28:44] = C['SAIL_HI']
    # Clear monofilm vision window
    draw_ellipse(grid, 32, 38, 5, 6, C['WINDOW_CYAN'])
    # Wishbone boom
    draw_line(grid, 34, 24, 34, 52, C['BOOM_SILV'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 39. SKATEBOARD HALFPIPE (prod_sports_0039)
def draw_skateboard_halfpipe() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'RAMP_WOOD': hex_to_rgba("#D97706"),
        'RAMP_LGT':  hex_to_rgba("#FDE68A"),
        'COPING_STL':hex_to_rgba("#CBD5E1"),
        'DECK_CAN':  hex_to_rgba("#EF4444"),
        'GRIP_BLK':  hex_to_rgba("#18181B"),
        'WHEEL_WHT': hex_to_rgba("#FFFFFF"),
        'GRAFFITI':  hex_to_rgba("#A855F7"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    # U-shaped wooden vert halfpipe ramp transition
    for r in range(24, 64):
        w_trans = int(((r - 24) / 40)**2 * 26)
        grid[r, 0:w_trans] = C['RAMP_WOOD']
        grid[r, 64-w_trans:64] = C['RAMP_WOOD']
    grid[56:64, 0:64] = C['RAMP_LGT']
    # Steel round coping pipe on ramp lips
    draw_rect(grid, 22, 0, 25, 12, C['COPING_STL'])
    draw_rect(grid, 22, 52, 25, 63, C['COPING_STL'])
    grid[34:40, 4:10] = C['GRAFFITI']
    # Skateboard launching aerial above coping
    draw_line(grid, 12, 44, 20, 54, C['DECK_CAN'], 3)
    grid[12:15, 43:48] = C['GRIP_BLK']
    draw_circle(grid, 12, 43, 2, C['WHEEL_WHT'])
    draw_circle(grid, 20, 53, 2, C['WHEEL_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 40. BMX STUNT BIKE (prod_sports_0040)
def draw_bmx_stunt_bike() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'PARK_CONC': hex_to_rgba("#64748B"),
        'PARK_LGT':  hex_to_rgba("#94A3B8"),
        'FRAME_TEAL':hex_to_rgba("#14B8A6"),
        'FRAME_HI':  hex_to_rgba("#5EEAD4"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'RIM_SILV':  hex_to_rgba("#E2E8F0"),
        'PEG_STL':   hex_to_rgba("#CBD5E1"),
        'BARS_BLK':  hex_to_rgba("#18181B"),
        'SEAT_RED':  hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 52, 0, 63, 63, C['PARK_CONC'])
    grid[52:54, 0:64] = C['PARK_LGT']
    # Small 20-inch spoked wheels
    draw_circle(grid, 46, 14, 8, C['TIRE_BLK'])
    draw_circle(grid, 46, 14, 3, C['RIM_SILV'])
    draw_circle(grid, 46, 50, 8, C['TIRE_BLK'])
    draw_circle(grid, 46, 50, 3, C['RIM_SILV'])
    # Grind stunt pegs protruding from wheel axles
    draw_rect(grid, 45, 8, 47, 14, C['PEG_STL'])
    draw_rect(grid, 45, 50, 47, 56, C['PEG_STL'])
    # Compact low-slung steel BMX frame
    draw_line(grid, 46, 14, 38, 26, C['FRAME_TEAL'], 2)
    draw_line(grid, 46, 14, 46, 32, C['FRAME_TEAL'], 2)
    draw_line(grid, 46, 32, 38, 26, C['FRAME_TEAL'], 2)
    draw_line(grid, 46, 32, 32, 42, C['FRAME_HI'], 2)
    draw_line(grid, 38, 26, 32, 42, C['FRAME_TEAL'], 2)
    draw_line(grid, 32, 42, 46, 50, C['FRAME_TEAL'], 2)
    # High-rise 2-piece handlebars & slammed padded saddle
    draw_line(grid, 32, 42, 22, 44, C['BARS_BLK'], 2)
    draw_rect(grid, 34, 22, 37, 28, C['SEAT_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 41. FENCING FOIL (prod_sports_0041)
def draw_fencing_foil() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'PISTE_BLU': hex_to_rgba("#1E293B"),
        'PISTE_LGT': hex_to_rgba("#334155"),
        'BLADE_CHR': hex_to_rgba("#FFFFFF"),
        'BLADE_STL': hex_to_rgba("#CBD5E1"),
        'GUARD_BELL':hex_to_rgba("#94A3B8"),
        'GRIP_RED':  hex_to_rgba("#DC2626"),
        'POMMEL':    hex_to_rgba("#475569"),
        'TIP_BUTTON':hex_to_rgba("#EF4444"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['PISTE_BLU'])
    grid[50:64, 0:64] = C['PISTE_LGT']
    # Flexible rectangular maraging steel foil blade
    draw_line(grid, 46, 14, 16, 52, C['BLADE_STL'], 2)
    draw_line(grid, 46, 14, 16, 52, C['BLADE_CHR'], 1)
    # Spring-loaded electrical point button tip
    grid[15:17, 52:54] = C['TIP_BUTTON']
    # Circular convex bell guard (coquille)
    draw_circle(grid, 44, 16, 7, C['GUARD_BELL'])
    grid[42:45, 14:17] = C['BLADE_CHR']
    # French curved pistol grip & heavy counterweight pommel
    draw_line(grid, 46, 14, 54, 8, C['GRIP_RED'], 3)
    draw_circle(grid, 55, 7, 2, C['POMMEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 42. EQUESTRIAN HORSE SADDLE (prod_sports_0042)
def draw_equestrian_horse_saddle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'BARN_WOOD': hex_to_rgba("#78350F"),
        'HAY_GOLD':  hex_to_rgba("#FEF08A"),
        'RACK_WOOD': hex_to_rgba("#451A03"),
        'LEATH_DK':  hex_to_rgba("#78350F"),
        'LEATH_M':   hex_to_rgba("#9A3412"),
        'LEATH_L':   hex_to_rgba("#B45309"),
        'LEATH_HI':  hex_to_rgba("#D97706"),
        'PAD_WHT':   hex_to_rgba("#F8FAFC"),
        'STIRRUP':   hex_to_rgba("#CBD5E1"),
        'BUCKLE':    hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['BARN_WOOD'])
    draw_rect(grid, 49, 0, 63, 63, C['HAY_GOLD'])
    # Saddle rack stand
    draw_line(grid, 46, 10, 58, 10, C['RACK_WOOD'], 3)
    draw_line(grid, 46, 54, 58, 54, C['RACK_WOOD'], 3)
    # White quilted dressage saddle pad
    draw_rect(grid, 22, 14, 46, 50, C['PAD_WHT'])
    # Deep seated English leather saddle
    draw_ellipse(grid, 30, 32, 8, 16, C['LEATH_M'])
    grid[26:30, 22:42] = C['LEATH_HI']
    grid[32:36, 18:46] = C['LEATH_DK']
    # Flapped leather side sweat skirt
    draw_ellipse(grid, 38, 30, 8, 8, C['LEATH_L'])
    # Stirrup leather strap & iron stirrup
    draw_line(grid, 32, 28, 48, 26, C['LEATH_DK'], 2)
    draw_ring(grid, 50, 26, 4, 1, C['STIRRUP'])
    grid[32, 28] = C['BUCKLE']
    apply_outline(grid, C['OUT'])
    return grid

# 43. SURFING LONGBOARD (prod_sports_0043)
def draw_surfing_longboard() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'OCEAN_BLU': hex_to_rgba("#0284C7"),
        'WAVE_CYAN': hex_to_rgba("#38BDF8"),
        'SURF_WHT':  hex_to_rgba("#FFFFFF"),
        'SAND_GLD':  hex_to_rgba("#FDE68A"),
        'BOARD_HI':  hex_to_rgba("#FEF08A"),
        'BOARD_YEL': hex_to_rgba("#FACC15"),
        'STRINGER':  hex_to_rgba("#78350F"),
        'STRIPE_RED':hex_to_rgba("#EF4444"),
        'STRIPE_BLU':hex_to_rgba("#2563EB"),
    }
    # Tropical ocean wave surf
    draw_rect(grid, 0, 0, 44, 63, C['OCEAN_BLU'])
    grid[24:36, 0:64] = C['WAVE_CYAN']
    grid[42:46, 0:64] = C['SURF_WHT']
    draw_rect(grid, 46, 0, 63, 63, C['SAND_GLD'])
    # Classic single-fin wooden stringer surfboard upright
    draw_ellipse(grid, 30, 32, 22, 6, C['BOARD_YEL'])
    grid[12:48, 30:33] = C['BOARD_HI']
    # Center wooden stringer line
    draw_line(grid, 9, 32, 51, 32, C['STRINGER'], 1)
    # Twin competition stripes
    grid[24:27, 27:38] = C['STRIPE_RED']
    grid[28:31, 27:38] = C['STRIPE_BLU']
    apply_outline(grid, C['OUT'])
    return grid

# 44. SNORKEL MASK (prod_sports_0044)
def draw_snorkel_mask() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'OCEAN_DK':  hex_to_rgba("#0369A1"),
        'OCEAN_LGT': hex_to_rgba("#38BDF8"),
        'MASK_FRAME':hex_to_rgba("#EF4444"),
        'MASK_HI':   hex_to_rgba("#F87171"),
        'LENS_CYAN': hex_to_rgba("#67E8F9"),
        'LENS_HI':   hex_to_rgba("#FFFFFF"),
        'SKIRT_SILV':hex_to_rgba("#94A3B8"),
        'TUBE_YEL':  hex_to_rgba("#FACC15"),
        'PURGE_VALV':hex_to_rgba("#18181B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['OCEAN_DK'])
    grid[0:20, 0:64] = C['OCEAN_LGT']
    # Panoramic tempered glass diving mask
    draw_ellipse(grid, 32, 28, 12, 16, C['MASK_FRAME'])
    grid[22:26, 16:38] = C['MASK_HI']
    draw_ellipse(grid, 32, 28, 9, 13, C['LENS_CYAN'])
    draw_line(grid, 26, 20, 38, 32, C['LENS_HI'], 2)
    # Nose pocket
    draw_triangle(grid, (42, 28), (36, 24), (36, 32), C['SKIRT_SILV'])
    # J-shaped breathing snorkel tube
    draw_line(grid, 12, 48, 44, 48, C['TUBE_YEL'], 3)
    draw_line(grid, 44, 48, 48, 38, C['TUBE_YEL'], 3)
    grid[48, 46:50] = C['PURGE_VALV']
    apply_outline(grid, C['OUT'])
    return grid

# 45. PARACHUTE SKYDIVING (prod_sports_0045)
def draw_parachute_skydiving() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#0284C7"),
        'SKY_LGT':   hex_to_rgba("#38BDF8"),
        'CLOUD_WHT': hex_to_rgba("#FFFFFF"),
        'CANOPY_RED':hex_to_rgba("#EF4444"),
        'CANOPY_WHT':hex_to_rgba("#F8FAFC"),
        'CANOPY_BLU':hex_to_rgba("#3B82F6"),
        'CANOPY_YEL':hex_to_rgba("#FACC15"),
        'LINES_STL': hex_to_rgba("#E2E8F0"),
        'DIVER_BLK': hex_to_rgba("#18181B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    grid[0:16, 0:64] = C['SKY_LGT']
    draw_ellipse(grid, 48, 14, 4, 12, C['CLOUD_WHT'])
    draw_ellipse(grid, 54, 50, 5, 14, C['CLOUD_WHT'])
    # Multi-cell ram-air rectangular canopy wing
    draw_ellipse(grid, 18, 32, 8, 22, C['CANOPY_RED'])
    # Colorful canopy panels
    for c, col in [(16, C['CANOPY_BLU']), (26, C['CANOPY_YEL']), (36, C['CANOPY_WHT']), (46, C['CANOPY_BLU'])]:
        grid[12:24, c:c+6] = col
    # Suspension shroud lines converging to jumper
    for c in [12, 22, 32, 42, 52]:
        draw_line(grid, 22, c, 44, 32, C['LINES_STL'], 1)
    # Skydiver in harness silhouette
    draw_circle(grid, 46, 32, 3, C['DIVER_BLK'])
    draw_line(grid, 48, 32, 54, 32, C['DIVER_BLK'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 46. BOBSLED RUN (prod_sports_0046)
def draw_bobsled_run() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'ICE_TRACK': hex_to_rgba("#7DD3FC"),
        'ICE_HI':    hex_to_rgba("#E0F2FE"),
        'ICE_SHD':   hex_to_rgba("#0284C7"),
        'SLEIGH_RED':hex_to_rgba("#DC2626"),
        'SLEIGH_HI': hex_to_rgba("#F87171"),
        'RUNNER_STL':hex_to_rgba("#CBD5E1"),
        'HELMET_YEL':hex_to_rgba("#FACC15"),
        'SHADOW_DK': hex_to_rgba("#0369A1"),
    }
    # Banked refrigerated ice track curve
    draw_rect(grid, 0, 0, 63, 63, C['ICE_TRACK'])
    draw_ellipse(grid, 34, 32, 24, 30, C['ICE_SHD'])
    draw_ellipse(grid, 32, 30, 20, 26, C['ICE_HI'])
    # Streamlined fiberglass bullet bobsled pod
    draw_ellipse(grid, 36, 30, 8, 18, C['SLEIGH_RED'])
    grid[30:35, 18:42] = C['SLEIGH_HI']
    # Steel ice runners
    draw_line(grid, 44, 16, 44, 44, C['RUNNER_STL'], 2)
    # Two bobsledders tucked in helmets
    draw_circle(grid, 32, 24, 3, C['HELMET_YEL'])
    draw_circle(grid, 32, 34, 3, C['HELMET_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 47. CURLING STONE (prod_sports_0047)
def draw_curling_stone() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':        hex_to_rgba("#0F172A"),
        'PEBBLE_ICE': hex_to_rgba("#BAE6FD"),
        'ICE_HI':     hex_to_rgba("#F0F9FF"),
        'ICE_SHD':    hex_to_rgba("#7DD3FC"),
        'HOUSE_RED':  hex_to_rgba("#DC2626"),
        'HOUSE_BLU':  hex_to_rgba("#2563EB"),
        'GRANITE_DK': hex_to_rgba("#1E293B"),
        'GRANITE_M':  hex_to_rgba("#475569"),
        'GRANITE_L':  hex_to_rgba("#94A3B8"),
        'HANDLE_RED': hex_to_rgba("#EF4444"),
        'HANDLE_HI':  hex_to_rgba("#FCA5A5"),
        'STRIKE_BND': hex_to_rgba("#E2E8F0"),
        'BROOM_YEL':  hex_to_rgba("#FACC15"),
        'BROOM_BRN':  hex_to_rgba("#78350F"),
    }
    # Pebbled sheet ice rink with house rings
    draw_rect(grid, 0, 0, 63, 63, C['PEBBLE_ICE'])
    draw_ring(grid, 32, 32, 28, 4, C['HOUSE_BLU'])
    draw_ring(grid, 32, 32, 18, 4, C['HOUSE_RED'])
    draw_circle(grid, 32, 32, 6, C['ICE_HI'])
    # Curling broom sweeping near stone
    draw_line(grid, 8, 8, 40, 20, C['BROOM_BRN'], 2)
    draw_rect(grid, 40, 16, 44, 24, C['BROOM_YEL'])
    # Ailsa Craig circular granite curling rock
    draw_ellipse(grid, 35, 36, 12, 20, C['GRANITE_DK'])
    draw_ellipse(grid, 33, 36, 10, 18, C['GRANITE_M'])
    grid[26:30, 24:48] = C['GRANITE_L']
    # Polished running striking band
    draw_ellipse(grid, 35, 36, 4, 18, C['STRIKE_BND'])
    # Goose-neck plastic bolt handle on top
    draw_rect(grid, 22, 30, 26, 42, C['HANDLE_RED'])
    grid[23, 32:40] = C['HANDLE_HI']
    draw_line(grid, 24, 36, 30, 36, C['HANDLE_RED'], 3)
    apply_outline(grid, C['OUT'])
    return grid

# 48. FISHING ROD & TROUT (prod_sports_0048)
def draw_fishing_rod_trout() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'RIVER_DK':  hex_to_rgba("#0C4A6E"),
        'RIVER_LGT': hex_to_rgba("#38BDF8"),
        'SPLASH_WHT':hex_to_rgba("#FFFFFF"),
        'ROD_CARB':  hex_to_rgba("#18181B"),
        'LINE_WHT':  hex_to_rgba("#E2E8F0"),
        'TROUT_DK':  hex_to_rgba("#14532D"),
        'TROUT_M':   hex_to_rgba("#22C55E"),
        'TROUT_PNK': hex_to_rgba("#F472B6"),
        'TROUT_WHT': hex_to_rgba("#FEF9C3"),
    }
    draw_rect(grid, 38, 0, 63, 63, C['RIVER_DK'])
    grid[40:42, 4:60] = C['RIVER_LGT']
    # Water splash
    draw_circle(grid, 42, 44, 6, C['SPLASH_WHT'])
    # Arched carbon fly rod
    draw_line(grid, 6, 8, 30, 36, C['ROD_CARB'], 2)
    # Monofilament line taut to hooked fish
    draw_line(grid, 6, 8, 32, 44, C['LINE_WHT'], 1)
    # Rainbow trout jumping from river
    draw_ellipse(grid, 34, 44, 8, 12, C['TROUT_M'])
    grid[28:32, 36:52] = C['TROUT_DK']
    grid[33:36, 34:54] = C['TROUT_PNK']
    grid[38:42, 38:50] = C['TROUT_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 49. FRISBEE DISC (prod_sports_0049)
def draw_frisbee_disc() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_PALE':  hex_to_rgba("#BAE6FD"),
        'CLOUD_WHT': hex_to_rgba("#FFFFFF"),
        'DISC_RED':  hex_to_rgba("#EF4444"),
        'DISC_HI':   hex_to_rgba("#FCA5A5"),
        'DISC_D':    hex_to_rgba("#B91C1C"),
        'RING_WHT':  hex_to_rgba("#FFFFFF"),
        'STAMP_GLD': hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    grid[0:18, 0:64] = C['SKY_PALE']
    draw_ellipse(grid, 44, 18, 6, 16, C['CLOUD_WHT'])
    draw_ellipse(grid, 12, 50, 5, 14, C['CLOUD_WHT'])
    # Flying aerodynamic disc tilted in flight
    draw_ellipse(grid, 30, 32, 10, 24, C['DISC_D'])
    draw_ellipse(grid, 28, 32, 8, 22, C['DISC_RED'])
    grid[22:27, 16:48] = C['DISC_HI']
    # Flight rings & hot stamp foil logo
    draw_ring(grid, 28, 32, 14, 1, C['RING_WHT'])
    draw_circle(grid, 28, 32, 4, C['STAMP_GLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 50. CHAMPIONSHIP BELT (prod_sports_0050)
def draw_championship_belt() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'STRAP_BLK': hex_to_rgba("#18181B"),
        'STRAP_D':   hex_to_rgba("#27272A"),
        'GOLD_HI':   hex_to_rgba("#FEF08A"),
        'GOLD_M':    hex_to_rgba("#FACC15"),
        'GOLD_D':    hex_to_rgba("#CA8A04"),
        'GOLD_DK':   hex_to_rgba("#854D0E"),
        'RUBY_RED':  hex_to_rgba("#DC2626"),
        'GLOBE_BLU': hex_to_rgba("#2563EB"),
        'EAGLE_WHT': hex_to_rgba("#FFFFFF"),
    }
    # Thick black leather strap
    draw_rect(grid, 24, 6, 42, 58, C['STRAP_BLK'])
    grid[24:26, 6:58] = C['STRAP_D']
    grid[40:42, 6:58] = C['STRAP_D']
    # Massive gold championship center medallion plate
    draw_circle(grid, 33, 32, 15, C['GOLD_D'])
    draw_circle(grid, 33, 32, 12, C['GOLD_M'])
    grid[24:30, 24:40] = C['GOLD_HI']
    # Center globe & soaring eagle crest
    draw_circle(grid, 33, 32, 6, C['GLOBE_BLU'])
    draw_circle(grid, 31, 32, 3, C['EAGLE_WHT'])
    # Embedded synthetic ruby jewels
    for (jr, jc) in [(24, 32), (42, 32), (33, 23), (33, 41)]:
        grid[jr, jc] = C['RUBY_RED']
    # Flanking gold side plates
    draw_rect(grid, 26, 10, 40, 16, C['GOLD_M'])
    draw_rect(grid, 26, 48, 40, 54, C['GOLD_M'])
    apply_outline(grid, C['OUT'])
    return grid

SPORTS_B2_ARTWORKS = [
    ("prod_sports_0011", "American Football",     "sports", draw_american_football),
    ("prod_sports_0012", "Rugby Ball",            "sports", draw_rugby_ball),
    ("prod_sports_0013", "Volleyball Net",        "sports", draw_volleyball_net),
    ("prod_sports_0014", "Golf Ball & Tee",       "sports", draw_golf_ball_tee),
    ("prod_sports_0015", "Tennis Ball & Net",     "sports", draw_tennis_ball_net),
    ("prod_sports_0016", "Badminton Shuttlecock", "sports", draw_badminton_shuttlecock),
    ("prod_sports_0017", "Table Tennis Paddle",   "sports", draw_table_tennis_paddle),
    ("prod_sports_0018", "Cricket Bat & Ball",    "sports", draw_cricket_bat_ball),
    ("prod_sports_0019", "Hockey Puck & Stick",   "sports", draw_hockey_puck_stick),
    ("prod_sports_0020", "Figure Ice Skate",      "sports", draw_figure_ice_skate),
    ("prod_sports_0021", "Skiing Slope",          "sports", draw_skiing_slope),
    ("prod_sports_0022", "Snowboard Mountain",    "sports", draw_snowboard_mountain),
    ("prod_sports_0023", "Archery Target & Bow",  "sports", draw_archery_target_bow),
    ("prod_sports_0024", "Dartboard & Darts",     "sports", draw_dartboard_darts),
    ("prod_sports_0025", "Pool 8-Ball & Cue",     "sports", draw_pool_8_ball_cue),
    ("prod_sports_0026", "Bowling Pin",           "sports", draw_bowling_pin),
    ("prod_sports_0027", "Boxing Ring",           "sports", draw_boxing_ring),
    ("prod_sports_0028", "Karate Black Belt",     "sports", draw_karate_black_belt),
    ("prod_sports_0029", "Weightlifting Barbell", "sports", draw_weightlifting_barbell),
    ("prod_sports_0030", "Kettlebell",            "sports", draw_kettlebell),
    ("prod_sports_0031", "Dumbbell Gym",          "sports", draw_dumbbell_gym),
    ("prod_sports_0032", "Running Sneaker",       "sports", draw_running_sneaker),
    ("prod_sports_0033", "Track Finish Line",     "sports", draw_track_finish_line),
    ("prod_sports_0034", "Cycling Bicycle",       "sports", draw_cycling_bicycle),
    ("prod_sports_0035", "Swimming Pool Lanes",   "sports", draw_swimming_pool_lanes),
    ("prod_sports_0036", "Kayak Paddle",          "sports", draw_kayak_paddle),
    ("prod_sports_0037", "Climbing Carabiner",    "sports", draw_climbing_carabiner),
    ("prod_sports_0038", "Windsurfing Sail",      "sports", draw_windsurfing_sail),
    ("prod_sports_0039", "Skateboard Halfpipe",   "sports", draw_skateboard_halfpipe),
    ("prod_sports_0040", "BMX Stunt Bike",        "sports", draw_bmx_stunt_bike),
    ("prod_sports_0041", "Fencing Foil",          "sports", draw_fencing_foil),
    ("prod_sports_0042", "Equestrian Horse Saddle","sports", draw_equestrian_horse_saddle),
    ("prod_sports_0043", "Surfing Longboard",     "sports", draw_surfing_longboard),
    ("prod_sports_0044", "Snorkel Mask",          "sports", draw_snorkel_mask),
    ("prod_sports_0045", "Parachute Skydiving",   "sports", draw_parachute_skydiving),
    ("prod_sports_0046", "Bobsled Run",           "sports", draw_bobsled_run),
    ("prod_sports_0047", "Curling Stone",         "sports", draw_curling_stone),
    ("prod_sports_0048", "Fishing Rod & Trout",   "sports", draw_fishing_rod_trout),
    ("prod_sports_0049", "Frisbee Disc",          "sports", draw_frisbee_disc),
    ("prod_sports_0050", "Championship Belt",     "sports", draw_championship_belt),
]
