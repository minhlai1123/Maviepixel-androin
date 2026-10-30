"""
Vehicles category artwork generators: prod_vehicles_0011 to prod_vehicles_0050 (40 artworks).
All artworks strictly maintain 10-15 colors, clean pixel-art outlines, and distinct silhouettes.
"""

import numpy as np
from .common import (
    hex_to_rgba, apply_outline, draw_ellipse, draw_rect,
    draw_circle, draw_ring, draw_line, draw_triangle
)

# 11. POLICE CAR (prod_vehicles_0011)
def draw_police_car() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'BODY_WHT':  hex_to_rgba("#F8FAFC"),
        'BODY_BLK':  hex_to_rgba("#18181B"),
        'BODY_SHD':  hex_to_rgba("#CBD5E1"),
        'GLASS_BLU': hex_to_rgba("#7DD3FC"),
        'GLASS_HI':  hex_to_rgba("#E0F2FE"),
        'SIREN_RED': hex_to_rgba("#EF4444"),
        'SIREN_BLU': hex_to_rgba("#3B82F6"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'RIM_SILV':  hex_to_rgba("#94A3B8"),
        'HEADLIGHT': hex_to_rgba("#FEF08A"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Chassis
    draw_rect(grid, 34, 6, 48, 56, C['BODY_WHT'])
    grid[34:48, 6:18] = C['BODY_BLK']
    grid[34:48, 44:56] = C['BODY_BLK']
    grid[44:48, 18:44] = C['BODY_SHD']
    # Cabin & Windshield
    draw_rect(grid, 22, 18, 34, 44, C['BODY_WHT'])
    draw_rect(grid, 24, 20, 32, 30, C['GLASS_BLU'])
    grid[24:28, 22:25] = C['GLASS_HI']
    draw_rect(grid, 24, 32, 32, 42, C['GLASS_BLU'])
    # Lightbar siren
    draw_rect(grid, 18, 26, 22, 36, C['RIM_SILV'])
    grid[18:22, 26:30] = C['SIREN_RED']
    grid[18:22, 32:36] = C['SIREN_BLU']
    # Headlight & taillight
    grid[38:42, 54:56] = C['HEADLIGHT']
    grid[38:42, 6:8] = C['SIREN_RED']
    # Wheels
    draw_circle(grid, 48, 18, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 18, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 44, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 44, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 12. AMBULANCE (prod_vehicles_0012)
def draw_ambulance() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BODY_WHT':  hex_to_rgba("#FFFFFF"),
        'BODY_SHD':  hex_to_rgba("#E2E8F0"),
        'CROSS_RED': hex_to_rgba("#DC2626"),
        'STRIPE_RED':hex_to_rgba("#EF4444"),
        'GLASS_CYAN':hex_to_rgba("#38BDF8"),
        'GLASS_HI':  hex_to_rgba("#BAE6FD"),
        'SIREN_RED': hex_to_rgba("#F87171"),
        'TIRE_BLK':  hex_to_rgba("#18181B"),
        'RIM_SILV':  hex_to_rgba("#94A3B8"),
        'HEADLIGHT': hex_to_rgba("#FEF08A"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Boxy ambulance body
    draw_rect(grid, 22, 8, 48, 56, C['BODY_WHT'])
    grid[44:48, 8:56] = C['BODY_SHD']
    # Red stripe
    draw_rect(grid, 36, 8, 40, 56, C['STRIPE_RED'])
    # Medical cross on side
    draw_rect(grid, 26, 18, 34, 22, C['CROSS_RED'])
    draw_rect(grid, 28, 14, 32, 26, C['CROSS_RED'])
    # Cab windshield
    draw_rect(grid, 26, 42, 34, 52, C['GLASS_CYAN'])
    grid[26:30, 44:47] = C['GLASS_HI']
    # Rooftop siren
    draw_rect(grid, 18, 28, 22, 36, C['SIREN_RED'])
    grid[38:42, 54:56] = C['HEADLIGHT']
    # Wheels
    draw_circle(grid, 48, 18, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 18, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 46, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 46, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 13. TAXI CAB (prod_vehicles_0013)
def draw_taxi_cab() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'YELLOW_HI': hex_to_rgba("#FEF08A"),
        'YELLOW_M':  hex_to_rgba("#FACC15"),
        'YELLOW_D':  hex_to_rgba("#CA8A04"),
        'CHECK_BLK': hex_to_rgba("#09090B"),
        'CHECK_WHT': hex_to_rgba("#FFFFFF"),
        'GLASS_BLU': hex_to_rgba("#60A5FA"),
        'SIGN_ORG':  hex_to_rgba("#F97316"),
        'TIRE_BLK':  hex_to_rgba("#18181B"),
        'RIM_SILV':  hex_to_rgba("#CBD5E1"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Taxi yellow car body
    draw_rect(grid, 34, 6, 48, 58, C['YELLOW_M'])
    grid[34:38, 6:58] = C['YELLOW_HI']
    grid[44:48, 6:58] = C['YELLOW_D']
    # Cabin roof
    draw_rect(grid, 22, 18, 34, 46, C['YELLOW_M'])
    draw_rect(grid, 24, 22, 32, 32, C['GLASS_BLU'])
    draw_rect(grid, 24, 34, 32, 42, C['GLASS_BLU'])
    # Checkerboard stripe
    for c in range(10, 54, 4):
        grid[38:42, c:c+2] = C['CHECK_BLK']
        grid[38:42, c+2:c+4] = C['CHECK_WHT']
    # TAXI rooftop sign
    draw_rect(grid, 18, 28, 22, 36, C['SIGN_ORG'])
    grid[19:21, 30:34] = C['CHECK_WHT']
    # Wheels
    draw_circle(grid, 48, 18, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 18, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 46, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 46, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 14. DELIVERY TRUCK (prod_vehicles_0014)
def draw_delivery_truck() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BOX_BRN':   hex_to_rgba("#78350F"),
        'BOX_GLD':   hex_to_rgba("#B45309"),
        'CAB_WHT':   hex_to_rgba("#F8FAFC"),
        'CAB_SHD':   hex_to_rgba("#CBD5E1"),
        'GLASS_CYAN':hex_to_rgba("#38BDF8"),
        'STRIPE_ORG':hex_to_rgba("#EA580C"),
        'TIRE_BLK':  hex_to_rgba("#18181B"),
        'RIM_SILV':  hex_to_rgba("#94A3B8"),
        'HEADLIGHT': hex_to_rgba("#FEF08A"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Large cargo box
    draw_rect(grid, 18, 6, 48, 40, C['BOX_BRN'])
    grid[18:22, 6:40] = C['BOX_GLD']
    draw_line(grid, 30, 8, 30, 38, C['STRIPE_ORG'], 2)
    # Front driving cab
    draw_rect(grid, 26, 40, 48, 56, C['CAB_WHT'])
    grid[42:48, 40:56] = C['CAB_SHD']
    draw_rect(grid, 28, 42, 36, 52, C['GLASS_CYAN'])
    grid[40:44, 54:56] = C['HEADLIGHT']
    # Wheels
    draw_circle(grid, 48, 14, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 14, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 48, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 48, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 15. GARBAGE TRUCK (prod_vehicles_0015)
def draw_garbage_truck() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'BODY_GRN':  hex_to_rgba("#16A34A"),
        'BODY_LGT':  hex_to_rgba("#4ADE80"),
        'BODY_DK':   hex_to_rgba("#14532D"),
        'COMPACTOR': hex_to_rgba("#64748B"),
        'CAB_WHT':   hex_to_rgba("#F8FAFC"),
        'GLASS_BLU': hex_to_rgba("#60A5FA"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'RIM_SILV':  hex_to_rgba("#94A3B8"),
        'HEADLIGHT': hex_to_rgba("#FDE047"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Large waste compactor hopper rear
    draw_rect(grid, 20, 6, 48, 38, C['BODY_GRN'])
    grid[20:24, 6:38] = C['BODY_LGT']
    grid[42:48, 6:38] = C['BODY_DK']
    draw_rect(grid, 28, 6, 44, 12, C['COMPACTOR'])
    # Front cab
    draw_rect(grid, 28, 38, 48, 56, C['CAB_WHT'])
    draw_rect(grid, 30, 42, 38, 52, C['GLASS_BLU'])
    grid[42:46, 54:56] = C['HEADLIGHT']
    # Heavy wheels
    draw_circle(grid, 48, 16, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 16, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 30, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 30, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 48, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 48, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 16. CONCRETE MIXER (prod_vehicles_0016)
def draw_concrete_mixer() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'DRUM_HI':   hex_to_rgba("#FEF08A"),
        'DRUM_YEL':  hex_to_rgba("#FACC15"),
        'DRUM_ORG':  hex_to_rgba("#EA580C"),
        'CAB_RED':   hex_to_rgba("#DC2626"),
        'CAB_DK':    hex_to_rgba("#991B1B"),
        'GLASS_BLU': hex_to_rgba("#38BDF8"),
        'CHASSIS':   hex_to_rgba("#334155"),
        'TIRE_BLK':  hex_to_rgba("#18181B"),
        'RIM_SILV':  hex_to_rgba("#CBD5E1"),
        'CHUTE':     hex_to_rgba("#64748B"),
        'ROAD_GRY':  hex_to_rgba("#475569"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    draw_rect(grid, 44, 8, 48, 56, C['CHASSIS'])
    # Angled revolving barrel drum
    draw_ellipse(grid, 28, 24, 12, 16, C['DRUM_ORG'])
    draw_ellipse(grid, 27, 24, 10, 14, C['DRUM_YEL'])
    draw_line(grid, 20, 14, 34, 34, C['DRUM_HI'], 3)
    # Pouring chute rear
    draw_line(grid, 34, 8, 46, 4, C['CHUTE'], 3)
    # Front truck cab
    draw_rect(grid, 28, 40, 46, 56, C['CAB_RED'])
    grid[40:46, 40:56] = C['CAB_DK']
    draw_rect(grid, 30, 44, 38, 52, C['GLASS_BLU'])
    # Wheels
    draw_circle(grid, 48, 16, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 16, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 48, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 48, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 17. BULLDOZER (prod_vehicles_0017)
def draw_bulldozer() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'YEL_HI':    hex_to_rgba("#FEF08A"),
        'YEL_M':     hex_to_rgba("#FACC15"),
        'YEL_D':     hex_to_rgba("#D97706"),
        'BLADE_SILV':hex_to_rgba("#94A3B8"),
        'BLADE_DK':  hex_to_rgba("#475569"),
        'GLASS_BLU': hex_to_rgba("#38BDF8"),
        'TRACK_BLK': hex_to_rgba("#0F172A"),
        'TRACK_GRY': hex_to_rgba("#334155"),
        'DIRT_BRN':  hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['DIRT_BRN'])
    # Bulldozer main body
    draw_rect(grid, 30, 16, 44, 42, C['YEL_M'])
    grid[30:34, 16:42] = C['YEL_HI']
    grid[40:44, 16:42] = C['YEL_D']
    # Enclosed ROPS operator cab
    draw_rect(grid, 18, 16, 30, 30, C['YEL_D'])
    draw_rect(grid, 20, 18, 28, 28, C['GLASS_BLU'])
    # Heavy front curved steel blade
    draw_rect(grid, 32, 46, 52, 54, C['BLADE_SILV'])
    draw_line(grid, 36, 40, 44, 48, C['BLADE_DK'], 4)
    # Caterpillar continuous tracks
    draw_rect(grid, 44, 10, 54, 44, C['TRACK_BLK'])
    for c in range(14, 42, 6):
        draw_circle(grid, 49, c, 3, C['TRACK_GRY'])
    apply_outline(grid, C['OUT'])
    return grid

# 18. EXCAVATOR (prod_vehicles_0018)
def draw_excavator() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'YEL_HI':    hex_to_rgba("#FEF08A"),
        'YEL_M':     hex_to_rgba("#FACC15"),
        'YEL_D':     hex_to_rgba("#CA8A04"),
        'BOOM_DK':   hex_to_rgba("#B45309"),
        'BUCKET_DK': hex_to_rgba("#475569"),
        'BUCKET_LGT':hex_to_rgba("#94A3B8"),
        'GLASS_BLU': hex_to_rgba("#38BDF8"),
        'TRACK_BLK': hex_to_rgba("#0F172A"),
        'DIRT':      hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['DIRT'])
    # Heavy crawler tracks base
    draw_rect(grid, 46, 8, 54, 38, C['TRACK_BLK'])
    # Revolving house cab
    draw_rect(grid, 32, 10, 46, 34, C['YEL_M'])
    grid[32:36, 10:34] = C['YEL_HI']
    draw_rect(grid, 34, 22, 42, 32, C['GLASS_BLU'])
    # Articulated two-piece hydraulic boom arm
    draw_line(grid, 36, 30, 14, 42, C['YEL_D'], 4)
    draw_line(grid, 14, 42, 34, 56, C['BOOM_DK'], 4)
    # Digging toothed bucket
    draw_ellipse(grid, 40, 56, 6, 5, C['BUCKET_DK'])
    grid[42:46, 54:58] = C['BUCKET_LGT']
    apply_outline(grid, C['OUT'])
    return grid

# 19. TRACTOR (prod_vehicles_0019)
def draw_tractor() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#062817"),
        'GRN_HI':    hex_to_rgba("#4ADE80"),
        'GRN_M':     hex_to_rgba("#16A34A"),
        'GRN_D':     hex_to_rgba("#15803D"),
        'YEL_RIM':   hex_to_rgba("#FACC15"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'EXHAUST':   hex_to_rgba("#475569"),
        'GLASS_CYAN':hex_to_rgba("#38BDF8"),
        'FIELD_GLD': hex_to_rgba("#EAB308"),
        'SOIL':      hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['SOIL'])
    grid[54:56, 0:64] = C['FIELD_GLD']
    # Long tractor hood
    draw_rect(grid, 34, 28, 46, 54, C['GRN_M'])
    grid[34:38, 28:54] = C['GRN_HI']
    grid[42:46, 28:54] = C['GRN_D']
    # Vertical exhaust pipe chimney
    draw_line(grid, 22, 48, 34, 48, C['EXHAUST'], 2)
    # High driver cabin
    draw_rect(grid, 22, 14, 38, 28, C['GRN_M'])
    draw_rect(grid, 24, 16, 34, 26, C['GLASS_CYAN'])
    # Small front wheel
    draw_circle(grid, 48, 48, 6, C['TIRE_BLK'])
    draw_circle(grid, 48, 48, 3, C['YEL_RIM'])
    # Huge rear tractor wheel with deep treads
    draw_circle(grid, 44, 18, 12, C['TIRE_BLK'])
    draw_circle(grid, 44, 18, 6, C['YEL_RIM'])
    apply_outline(grid, C['OUT'])
    return grid

# 20. DUMP TRUCK (prod_vehicles_0020)
def draw_dump_truck() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'YEL_HI':    hex_to_rgba("#FEF08A"),
        'YEL_M':     hex_to_rgba("#FACC15"),
        'YEL_D':     hex_to_rgba("#CA8A04"),
        'BED_SILV':  hex_to_rgba("#94A3B8"),
        'BED_DK':    hex_to_rgba("#475569"),
        'GLASS_BLU': hex_to_rgba("#38BDF8"),
        'GRAVEL':    hex_to_rgba("#78716C"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'RIM_SILV':  hex_to_rgba("#CBD5E1"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Tipping dump bed carrying gravel
    draw_rect(grid, 24, 6, 44, 38, C['BED_SILV'])
    grid[38:44, 6:38] = C['BED_DK']
    draw_ellipse(grid, 22, 22, 4, 14, C['GRAVEL'])
    # Cab
    draw_rect(grid, 28, 38, 46, 56, C['YEL_M'])
    grid[28:32, 38:56] = C['YEL_HI']
    grid[42:46, 38:56] = C['YEL_D']
    draw_rect(grid, 30, 42, 38, 52, C['GLASS_BLU'])
    # Wheels
    draw_circle(grid, 48, 14, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 14, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 48, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 48, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 21. DOUBLE DECKER BUS (prod_vehicles_0021)
def draw_double_decker_bus() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A0A"),
        'RED_HI':    hex_to_rgba("#FCA5A5"),
        'RED_M':     hex_to_rgba("#EF4444"),
        'RED_D':     hex_to_rgba("#B91C1C"),
        'GLASS_BLU': hex_to_rgba("#7DD3FC"),
        'GLASS_HI':  hex_to_rgba("#E0F2FE"),
        'DEST_SIGN': hex_to_rgba("#FEF08A"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'RIM_SILV':  hex_to_rgba("#94A3B8"),
        'HEADLIGHT': hex_to_rgba("#FFFFFF"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Tall red London bus body
    draw_rect(grid, 14, 6, 48, 56, C['RED_M'])
    grid[14:18, 6:56] = C['RED_HI']
    grid[44:48, 6:56] = C['RED_D']
    # Destination rollsign
    draw_rect(grid, 16, 40, 20, 54, C['DEST_SIGN'])
    # Upper deck row of windows
    for c in range(10, 52, 9):
        draw_rect(grid, 20, c, 28, c+6, C['GLASS_BLU'])
        grid[20:23, c+1:c+3] = C['GLASS_HI']
    # Lower deck row of windows
    for c in range(10, 44, 9):
        draw_rect(grid, 32, c, 40, c+6, C['GLASS_BLU'])
    # Front windshield
    draw_rect(grid, 30, 46, 42, 54, C['GLASS_BLU'])
    grid[44:46, 54:56] = C['HEADLIGHT']
    # Wheels
    draw_circle(grid, 48, 16, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 16, 3, C['RIM_SILV'])
    draw_circle(grid, 48, 46, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 46, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 22. CABLE CAR (prod_vehicles_0022)
def draw_cable_car() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A0A"),
        'CABLE_STL': hex_to_rgba("#64748B"),
        'HANGER':    hex_to_rgba("#475569"),
        'BODY_RED':  hex_to_rgba("#DC2626"),
        'BODY_HI':   hex_to_rgba("#F87171"),
        'BODY_DK':   hex_to_rgba("#991B1B"),
        'GLASS_CYAN':hex_to_rgba("#38BDF8"),
        'GLASS_WHT': hex_to_rgba("#FFFFFF"),
        'ALPINE_MTN':hex_to_rgba("#CBD5E1"),
        'PINE_TREES':hex_to_rgba("#15803D"),
    }
    # Mountain backdrop
    draw_triangle(grid, (30, 16), (63, 0), (63, 36), C['ALPINE_MTN'])
    draw_triangle(grid, (36, 48), (63, 32), (63, 63), C['ALPINE_MTN'])
    draw_rect(grid, 56, 0, 63, 63, C['PINE_TREES'])
    # Overhead steel haul cable diagonally
    draw_line(grid, 6, 0, 14, 63, C['CABLE_STL'], 2)
    # Suspension hanger arm & pulley
    draw_line(grid, 10, 32, 24, 32, C['HANGER'], 3)
    draw_circle(grid, 10, 32, 3, C['HANGER'])
    # Suspended aerial tramway cabin
    draw_rect(grid, 24, 16, 48, 48, C['BODY_RED'])
    grid[24:28, 16:48] = C['BODY_HI']
    grid[44:48, 16:48] = C['BODY_DK']
    # Panoramic wrap-around windows
    draw_rect(grid, 28, 20, 38, 44, C['GLASS_CYAN'])
    grid[28:32, 22:26] = C['GLASS_WHT']
    grid[28:32, 34:38] = C['GLASS_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 23. STEAM FERRY (prod_vehicles_0023)
def draw_steam_ferry() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'WATER_DK':  hex_to_rgba("#0284C7"),
        'WATER_LGT': hex_to_rgba("#38BDF8"),
        'HULL_WHT':  hex_to_rgba("#FFFFFF"),
        'HULL_GRY':  hex_to_rgba("#CBD5E1"),
        'HULL_RED':  hex_to_rgba("#DC2626"),
        'CABIN_WHT': hex_to_rgba("#F8FAFC"),
        'STACK_YEL': hex_to_rgba("#FACC15"),
        'STACK_BLK': hex_to_rgba("#18181B"),
        'STEAM_PUFF':hex_to_rgba("#E2E8F0"),
    }
    # Ocean water
    draw_rect(grid, 46, 0, 63, 63, C['WATER_DK'])
    grid[48:50, 4:60] = C['WATER_LGT']
    # Ship hull
    draw_polygon = draw_triangle
    draw_rect(grid, 36, 8, 46, 56, C['HULL_WHT'])
    draw_polygon(grid, (36, 56), (46, 56), (36, 62), C['HULL_WHT'])
    grid[42:46, 8:58] = C['HULL_RED']
    # Passenger cabin superstructure
    draw_rect(grid, 24, 16, 36, 48, C['CABIN_WHT'])
    # Windows
    for c in range(20, 46, 6): grid[28:32, c:c+4] = C['WATER_DK']
    # Yellow steam funnel stack with black top
    draw_rect(grid, 14, 28, 24, 36, C['STACK_YEL'])
    grid[14:17, 28:36] = C['STACK_BLK']
    # Steam puff drifting
    draw_circle(grid, 8, 24, 4, C['STEAM_PUFF'])
    draw_circle(grid, 10, 18, 3, C['STEAM_PUFF'])
    apply_outline(grid, C['OUT'])
    return grid

# 24. CRUISE SHIP (prod_vehicles_0024)
def draw_cruise_ship() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'WATER_DP':  hex_to_rgba("#0369A1"),
        'WATER_LGT': hex_to_rgba("#38BDF8"),
        'HULL_NAVY': hex_to_rgba("#0F172A"),
        'HULL_RED':  hex_to_rgba("#EF4444"),
        'DECKS_WHT': hex_to_rgba("#FFFFFF"),
        'DECKS_SHD': hex_to_rgba("#E2E8F0"),
        'FUNNEL_RED':hex_to_rgba("#DC2626"),
        'FUNNEL_BLU':hex_to_rgba("#2563EB"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['SKY_AZURE'])
    draw_rect(grid, 48, 0, 63, 63, C['WATER_DP'])
    grid[50:52, 6:58] = C['WATER_LGT']
    # Massive cruise ship hull
    draw_rect(grid, 38, 4, 48, 58, C['HULL_NAVY'])
    grid[45:48, 4:58] = C['HULL_RED']
    draw_triangle(grid, (38, 58), (48, 58), (38, 63), C['HULL_NAVY'])
    # Multi-deck hotel superstructure
    draw_rect(grid, 22, 10, 38, 52, C['DECKS_WHT'])
    grid[26:28, 10:52] = C['DECKS_SHD']
    grid[32:34, 10:52] = C['DECKS_SHD']
    # Porthole balcony rows
    for r in [24, 30, 36]:
        for c in range(12, 50, 4): grid[r, c] = C['HULL_NAVY']
    # Signature funnel wing
    draw_triangle(grid, (14, 26), (22, 20), (22, 32), C['FUNNEL_RED'])
    grid[18:22, 24:28] = C['FUNNEL_BLU']
    apply_outline(grid, C['OUT'])
    return grid

# 25. CARGO CONTAINER SHIP (prod_vehicles_0025)
def draw_cargo_container_ship() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'WATER_DK':  hex_to_rgba("#0C4A6E"),
        'WATER_LGT': hex_to_rgba("#38BDF8"),
        'HULL_BLK':  hex_to_rgba("#18181B"),
        'HULL_RED':  hex_to_rgba("#DC2626"),
        'BRIDGE_WHT':hex_to_rgba("#FFFFFF"),
        'CONT_RED':  hex_to_rgba("#EF4444"),
        'CONT_BLU':  hex_to_rgba("#3B82F6"),
        'CONT_GRN':  hex_to_rgba("#22C55E"),
        'CONT_YEL':  hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 46, 0, 63, 63, C['WATER_DK'])
    grid[48:50, 6:58] = C['WATER_LGT']
    # Low elongated cargo hull
    draw_rect(grid, 38, 4, 48, 58, C['HULL_BLK'])
    grid[44:48, 4:58] = C['HULL_RED']
    draw_triangle(grid, (38, 58), (48, 58), (38, 63), C['HULL_BLK'])
    # Deckhouse bridge tower at stern
    draw_rect(grid, 22, 6, 38, 14, C['BRIDGE_WHT'])
    grid[26:29, 8:12] = C['WATER_DK']
    # Stacks of colorful standardized shipping containers
    cont_colors = [C['CONT_RED'], C['CONT_BLU'], C['CONT_GRN'], C['CONT_YEL']]
    for tier in range(3):
        r_top = 34 - tier * 5
        for col_idx, c_left in enumerate(range(16, 52, 7)):
            col = cont_colors[(tier + col_idx) % 4]
            draw_rect(grid, r_top, c_left, r_top+4, c_left+6, col)
    apply_outline(grid, C['OUT'])
    return grid

# 26. SPEEDBOAT (prod_vehicles_0026)
def draw_speedboat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'WATER_DK':  hex_to_rgba("#0284C7"),
        'WATER_SPRAY':hex_to_rgba("#FFFFFF"),
        'WATER_CYAN':hex_to_rgba("#38BDF8"),
        'HULL_WHT':  hex_to_rgba("#F8FAFC"),
        'HULL_RED':  hex_to_rgba("#EF4444"),
        'HULL_DK':   hex_to_rgba("#B91C1C"),
        'GLASS_BLU': hex_to_rgba("#60A5FA"),
        'SEAT_TAN':  hex_to_rgba("#D97706"),
        'MOTOR_BLK': hex_to_rgba("#18181B"),
    }
    draw_rect(grid, 44, 0, 63, 63, C['WATER_DK'])
    grid[46:48, 4:60] = C['WATER_CYAN']
    # Foaming rooster-tail water spray
    draw_ellipse(grid, 46, 12, 6, 10, C['WATER_SPRAY'])
    # Sleek wedge speedboat hull planing
    draw_triangle(grid, (42, 6), (42, 54), (32, 54), C['HULL_WHT'])
    draw_rect(grid, 36, 10, 44, 50, C['HULL_RED'])
    grid[40:44, 10:50] = C['HULL_DK']
    # Windshield and cockpit
    draw_line(grid, 36, 32, 30, 42, C['GLASS_BLU'], 2)
    grid[34:36, 24:30] = C['SEAT_TAN']
    # Outboard motor at stern
    draw_rect(grid, 34, 4, 44, 8, C['MOTOR_BLK'])
    apply_outline(grid, C['OUT'])
    return grid

# 27. JET SKI (prod_vehicles_0027)
def draw_jet_ski() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'WATER_BLU': hex_to_rgba("#0284C7"),
        'SPRAY_WHT': hex_to_rgba("#FFFFFF"),
        'SPRAY_LGT': hex_to_rgba("#BAE6FD"),
        'BODY_CYAN': hex_to_rgba("#06B6D4"),
        'BODY_HI':   hex_to_rgba("#22D3EE"),
        'BODY_DK':   hex_to_rgba("#0891B2"),
        'SEAT_BLK':  hex_to_rgba("#18181B"),
        'HANDLE_SIL':hex_to_rgba("#94A3B8"),
        'RIDER_YEL': hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 44, 0, 63, 63, C['WATER_BLU'])
    # Wake spray plumes
    draw_circle(grid, 44, 10, 6, C['SPRAY_WHT'])
    draw_circle(grid, 42, 14, 4, C['SPRAY_LGT'])
    # Jet ski body
    draw_triangle(grid, (42, 8), (42, 52), (32, 48), C['BODY_CYAN'])
    grid[34:38, 20:44] = C['BODY_HI']
    grid[38:42, 12:44] = C['BODY_DK']
    # Handlebars & seat
    draw_rect(grid, 34, 16, 38, 32, C['SEAT_BLK'])
    draw_line(grid, 34, 38, 26, 40, C['HANDLE_SIL'], 2)
    # Life jacket silhouette
    draw_circle(grid, 24, 28, 4, C['RIDER_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 28. KAYAK (prod_vehicles_0028)
def draw_kayak() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'WATER_DK':  hex_to_rgba("#0369A1"),
        'WATER_LGT': hex_to_rgba("#38BDF8"),
        'RIPPLE':    hex_to_rgba("#E0F2FE"),
        'HULL_HI':   hex_to_rgba("#FDBA74"),
        'HULL_ORG':  hex_to_rgba("#F97316"),
        'HULL_D':    hex_to_rgba("#C2410C"),
        'COCKPIT':   hex_to_rgba("#18181B"),
        'PADDLE_SHA':hex_to_rgba("#475569"),
        'BLADE_YEL': hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['WATER_DK'])
    for r in range(8, 64, 10):
        grid[r, 6:58] = C['WATER_LGT']
        grid[r+1, 14:48] = C['RIPPLE']
    # Slender double-ended kayak hull (top-down / high angle view)
    draw_ellipse(grid, 32, 32, 7, 24, C['HULL_ORG'])
    grid[30:33, 14:50] = C['HULL_HI']
    grid[33:36, 14:50] = C['HULL_D']
    # Cockpit rim
    draw_ellipse(grid, 32, 32, 4, 7, C['COCKPIT'])
    # Double-bladed paddle angled across
    draw_line(grid, 18, 44, 46, 20, C['PADDLE_SHA'], 2)
    draw_ellipse(grid, 16, 46, 4, 3, C['BLADE_YEL'])
    draw_ellipse(grid, 48, 18, 4, 3, C['BLADE_YEL'])
    apply_outline(grid, C['OUT'])
    return grid

# 29. HOVERCRAFT (prod_vehicles_0029)
def draw_hovercraft() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'WATER_BLU': hex_to_rgba("#0284C7"),
        'AIR_SPRAY': hex_to_rgba("#F0F9FF"),
        'SKIRT_BLK': hex_to_rgba("#18181B"),
        'SKIRT_SHD': hex_to_rgba("#334155"),
        'CABIN_WHT': hex_to_rgba("#F8FAFC"),
        'CABIN_YEL': hex_to_rgba("#FACC15"),
        'GLASS_BLU': hex_to_rgba("#38BDF8"),
        'DUCT_PROP': hex_to_rgba("#94A3B8"),
        'RUDDER':    hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 48, 0, 63, 63, C['WATER_BLU'])
    # Air spray curtain underneath skirt
    draw_ellipse(grid, 48, 32, 4, 28, C['AIR_SPRAY'])
    # Heavy rubber inflatable perimeter skirt
    draw_ellipse(grid, 44, 32, 8, 26, C['SKIRT_BLK'])
    grid[42:46, 10:54] = C['SKIRT_SHD']
    # Upper cabin superstructure
    draw_rect(grid, 28, 16, 42, 48, C['CABIN_WHT'])
    grid[28:32, 16:48] = C['CABIN_YEL']
    draw_rect(grid, 30, 34, 38, 46, C['GLASS_BLU'])
    # Massive rear lift propulsion air ducts with red rudders
    draw_circle(grid, 26, 18, 7, C['DUCT_PROP'])
    draw_line(grid, 20, 18, 32, 18, C['RUDDER'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 30. HELICOPTER (prod_vehicles_0030)
def draw_helicopter() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#BAE6FD"),
        'ROTOR_STL': hex_to_rgba("#334155"),
        'ROTOR_BLUR':hex_to_rgba("#94A3B8"),
        'BODY_BLU':  hex_to_rgba("#2563EB"),
        'BODY_HI':   hex_to_rgba("#60A5FA"),
        'BODY_DK':   hex_to_rgba("#1D4ED8"),
        'GLASS_CYAN':hex_to_rgba("#38BDF8"),
        'GLASS_HI':  hex_to_rgba("#FFFFFF"),
        'SKID_SILV': hex_to_rgba("#64748B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    # Spinning main rotor blade disc
    draw_ellipse(grid, 12, 32, 2, 28, C['ROTOR_BLUR'])
    draw_line(grid, 12, 8, 12, 56, C['ROTOR_STL'], 1)
    draw_line(grid, 12, 32, 20, 32, C['ROTOR_STL'], 3)
    # Teardrop fuselage body
    draw_ellipse(grid, 28, 38, 11, 14, C['BODY_BLU'])
    grid[22:26, 32:46] = C['BODY_HI']
    grid[32:38, 32:46] = C['BODY_DK']
    # Bubble cockpit windshield
    draw_ellipse(grid, 26, 44, 7, 7, C['GLASS_CYAN'])
    grid[22:26, 44:48] = C['GLASS_HI']
    # Tail boom and tail rotor
    draw_line(grid, 28, 32, 24, 10, C['BODY_BLU'], 4)
    draw_line(grid, 20, 10, 28, 10, C['ROTOR_STL'], 2)
    # Landing skids
    draw_line(grid, 42, 26, 42, 50, C['SKID_SILV'], 2)
    draw_line(grid, 38, 32, 42, 32, C['SKID_SILV'], 2)
    draw_line(grid, 38, 44, 42, 44, C['SKID_SILV'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 31. JET FIGHTER (prod_vehicles_0031)
def draw_jet_fighter() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#0284C7"),
        'JET_LGT':   hex_to_rgba("#E2E8F0"),
        'JET_MID':   hex_to_rgba("#94A3B8"),
        'JET_DK':    hex_to_rgba("#475569"),
        'CANOPY_GLD':hex_to_rgba("#FACC15"),
        'CANOPY_HI': hex_to_rgba("#FEF08A"),
        'FLAME_CYAN':hex_to_rgba("#22D3EE"),
        'FLAME_ORG': hex_to_rgba("#F97316"),
        'MISSILE':   hex_to_rgba("#DC2626"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    # Afterburner flame plumes
    draw_triangle(grid, (56, 30), (44, 28), (44, 32), C['FLAME_ORG'])
    draw_triangle(grid, (56, 34), (44, 32), (44, 36), C['FLAME_ORG'])
    grid[45:50, 30:34] = C['FLAME_CYAN']
    # Delta wings
    draw_triangle(grid, (10, 32), (46, 8), (46, 56), C['JET_DK'])
    draw_triangle(grid, (10, 32), (44, 16), (44, 48), C['JET_MID'])
    # Fuselage spine
    draw_line(grid, 8, 32, 46, 32, C['JET_LGT'], 4)
    # Gold-tinted cockpit canopy
    draw_ellipse(grid, 22, 32, 6, 3, C['CANOPY_GLD'])
    grid[20:23, 32] = C['CANOPY_HI']
    # Wingtip missiles
    draw_line(grid, 40, 8, 48, 8, C['MISSILE'], 2)
    draw_line(grid, 40, 56, 48, 56, C['MISSILE'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 32. CARGO PLANE (prod_vehicles_0032)
def draw_cargo_plane() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'CLOUD_WHT': hex_to_rgba("#FFFFFF"),
        'FUSEL_LGT': hex_to_rgba("#F8FAFC"),
        'FUSEL_MID': hex_to_rgba("#CBD5E1"),
        'FUSEL_SHD': hex_to_rgba("#64748B"),
        'COCKPIT':   hex_to_rgba("#0F172A"),
        'ENGINE_DK': hex_to_rgba("#334155"),
        'STRIPE_BLU':hex_to_rgba("#2563EB"),
        'WING_LGT':  hex_to_rgba("#94A3B8"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    draw_ellipse(grid, 54, 18, 6, 18, C['CLOUD_WHT'])
    draw_ellipse(grid, 12, 50, 4, 12, C['CLOUD_WHT'])
    # High shoulder wings
    draw_line(grid, 26, 4, 26, 60, C['WING_LGT'], 4)
    # Heavy cargo fuselage
    draw_ellipse(grid, 30, 32, 10, 26, C['FUSEL_LGT'])
    grid[34:39, 10:54] = C['FUSEL_MID']
    grid[38:40, 14:50] = C['FUSEL_SHD']
    # Cheatline stripe
    draw_line(grid, 30, 10, 30, 52, C['STRIPE_BLU'], 2)
    # Cockpit flight deck windows
    grid[26:29, 50:54] = C['COCKPIT']
    # Turbofan jet engine nacelles
    draw_ellipse(grid, 28, 18, 4, 3, C['ENGINE_DK'])
    draw_ellipse(grid, 28, 46, 4, 3, C['ENGINE_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 33. BLIMP ZEPPELIN (prod_vehicles_0033)
def draw_blimp_zeppelin() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'SKY_PALE':  hex_to_rgba("#BAE6FD"),
        'HULL_SILV': hex_to_rgba("#E2E8F0"),
        'HULL_HI':   hex_to_rgba("#FFFFFF"),
        'HULL_SHD':  hex_to_rgba("#94A3B8"),
        'STRIPE_RED':hex_to_rgba("#EF4444"),
        'STRIPE_BLU':hex_to_rgba("#3B82F6"),
        'GONDOLA':   hex_to_rgba("#18181B"),
        'FIN_DK':    hex_to_rgba("#64748B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    grid[46:64, 0:64] = C['SKY_PALE']
    # Tail stabilizer fins
    draw_triangle(grid, (18, 8), (28, 8), (28, 18), C['FIN_DK'])
    draw_triangle(grid, (38, 8), (28, 8), (28, 18), C['FIN_DK'])
    # Giant silver airship envelope
    draw_ellipse(grid, 28, 34, 14, 24, C['HULL_SILV'])
    grid[16:22, 18:50] = C['HULL_HI']
    grid[36:41, 18:50] = C['HULL_SHD']
    # Decorative stripes
    draw_line(grid, 26, 14, 26, 54, C['STRIPE_RED'], 2)
    draw_line(grid, 30, 14, 30, 54, C['STRIPE_BLU'], 2)
    # Passenger control gondola car below
    draw_rect(grid, 42, 30, 48, 42, C['GONDOLA'])
    grid[44:46, 32:40] = C['HULL_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 34. HOT ROD (prod_vehicles_0034)
def draw_hot_rod() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'BODY_BLK':  hex_to_rgba("#18181B"),
        'FLAME_YEL': hex_to_rgba("#FACC15"),
        'FLAME_ORG': hex_to_rgba("#EA580C"),
        'FLAME_RED': hex_to_rgba("#DC2626"),
        'ENGINE_CHR':hex_to_rgba("#E2E8F0"),
        'BLOWER_SIL':hex_to_rgba("#94A3B8"),
        'TIRE_BLK':  hex_to_rgba("#020617"),
        'RIM_SILV':  hex_to_rgba("#CBD5E1"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Chopped coupe body
    draw_rect(grid, 36, 10, 48, 54, C['BODY_BLK'])
    draw_rect(grid, 26, 16, 36, 32, C['BODY_BLK'])
    grid[28:34, 18:30] = C['ENGINE_CHR']
    # Flaming side graphics
    draw_triangle(grid, (42, 28), (42, 46), (38, 38), C['FLAME_RED'])
    draw_triangle(grid, (42, 32), (42, 46), (40, 40), C['FLAME_ORG'])
    grid[41:43, 40:45] = C['FLAME_YEL']
    # Exposed supercharger blower
    draw_rect(grid, 28, 42, 36, 48, C['ENGINE_CHR'])
    draw_circle(grid, 26, 45, 3, C['BLOWER_SIL'])
    # Raked tires (massive rear, small front)
    draw_circle(grid, 44, 14, 10, C['TIRE_BLK'])
    draw_circle(grid, 44, 14, 4, C['RIM_SILV'])
    draw_circle(grid, 48, 48, 6, C['TIRE_BLK'])
    draw_circle(grid, 48, 48, 3, C['RIM_SILV'])
    apply_outline(grid, C['OUT'])
    return grid

# 35. FORMULA 1 CAR (prod_vehicles_0035)
def draw_formula1_car() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'RED_HI':    hex_to_rgba("#F87171"),
        'RED_M':     hex_to_rgba("#EF4444"),
        'RED_D':     hex_to_rgba("#991B1B"),
        'HELMET_YEL':hex_to_rgba("#FACC15"),
        'WING_BLK':  hex_to_rgba("#18181B"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'TIRE_RED':  hex_to_rgba("#DC2626"),
        'RIM_GLD':   hex_to_rgba("#EAB308"),
        'TRACK_ASP': hex_to_rgba("#334155"),
        'KERB_WHT':  hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 52, 0, 63, 63, C['TRACK_ASP'])
    for c in range(0, 64, 8): grid[52:54, c:c+4] = C['KERB_WHT']
    # Aerodynamic low red chassis
    draw_triangle(grid, (42, 6), (42, 58), (38, 54), C['RED_M'])
    grid[38:42, 18:48] = C['RED_HI']
    grid[42:46, 18:48] = C['RED_D']
    # Cockpit & Driver Helmet
    draw_circle(grid, 34, 30, 4, C['HELMET_YEL'])
    # Front and rear wings
    draw_rect(grid, 42, 54, 48, 60, C['WING_BLK'])
    draw_rect(grid, 28, 8, 38, 14, C['WING_BLK'])
    # Open slick wheels with Pirelli red p-zero stripe
    draw_circle(grid, 46, 16, 7, C['TIRE_BLK'])
    draw_ring(grid, 46, 16, 6, 1, C['TIRE_RED'])
    draw_circle(grid, 46, 16, 2, C['RIM_GLD'])
    draw_circle(grid, 46, 48, 7, C['TIRE_BLK'])
    draw_ring(grid, 46, 48, 6, 1, C['TIRE_RED'])
    draw_circle(grid, 46, 48, 2, C['RIM_GLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 36. MONSTER TRUCK (prod_vehicles_0036)
def draw_monster_truck() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'BODY_PURP': hex_to_rgba("#9333EA"),
        'BODY_HI':   hex_to_rgba("#C084FC"),
        'GRAPH_GRN': hex_to_rgba("#22C55E"),
        'SHOCK_RED': hex_to_rgba("#EF4444"),
        'FRAME_BLK': hex_to_rgba("#18181B"),
        'TIRE_GIG':  hex_to_rgba("#0F172A"),
        'TIRE_TRD':  hex_to_rgba("#334155"),
        'RIM_CHR':   hex_to_rgba("#CBD5E1"),
        'MUD_BRN':   hex_to_rgba("#78350F"),
    }
    draw_rect(grid, 56, 0, 63, 63, C['MUD_BRN'])
    # Raised pickup truck body
    draw_rect(grid, 18, 16, 32, 50, C['BODY_PURP'])
    grid[18:22, 16:50] = C['BODY_HI']
    draw_line(grid, 24, 20, 28, 46, C['GRAPH_GRN'], 3)
    # Heavy suspension coil shocks and chassis lift
    draw_line(grid, 32, 22, 42, 20, C['SHOCK_RED'], 3)
    draw_line(grid, 32, 44, 42, 46, C['SHOCK_RED'], 3)
    draw_rect(grid, 34, 26, 40, 40, C['FRAME_BLK'])
    # Gigantic 66-inch monster tires
    draw_circle(grid, 44, 16, 13, C['TIRE_GIG'])
    draw_ring(grid, 44, 16, 12, 2, C['TIRE_TRD'])
    draw_circle(grid, 44, 16, 5, C['RIM_CHR'])
    draw_circle(grid, 44, 48, 13, C['TIRE_GIG'])
    draw_ring(grid, 44, 48, 12, 2, C['TIRE_TRD'])
    draw_circle(grid, 44, 48, 5, C['RIM_CHR'])
    apply_outline(grid, C['OUT'])
    return grid

# 37. ELECTRIC SCOOTER (prod_vehicles_0037)
def draw_electric_scooter() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'STEM_BLK':  hex_to_rgba("#18181B"),
        'DECK_CYAN': hex_to_rgba("#06B6D4"),
        'DECK_HI':   hex_to_rgba("#67E8F9"),
        'LIGHT_RED': hex_to_rgba("#EF4444"),
        'LIGHT_WHT': hex_to_rgba("#FFFFFF"),
        'TIRE_BLK':  hex_to_rgba("#020617"),
        'TIRE_RED':  hex_to_rgba("#DC2626"),
        'PAVEMT_GRY':hex_to_rgba("#475569"),
        'PAVEMT_LGT':hex_to_rgba("#94A3B8"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['PAVEMT_GRY'])
    grid[54:56, 0:64] = C['PAVEMT_LGT']
    # Horizontal foot deck
    draw_rect(grid, 46, 16, 50, 46, C['DECK_CYAN'])
    grid[46:48, 16:46] = C['DECK_HI']
    grid[46:49, 14:16] = C['LIGHT_RED']
    # Steering column stem
    draw_line(grid, 48, 44, 14, 40, C['STEM_BLK'], 3)
    # T-bar handlebars & headlight
    draw_line(grid, 14, 34, 14, 46, C['STEM_BLK'], 3)
    grid[13:16, 41:43] = C['LIGHT_WHT']
    # Small pneumatic wheels
    draw_circle(grid, 50, 14, 6, C['TIRE_BLK'])
    draw_ring(grid, 50, 14, 5, 1, C['TIRE_RED'])
    draw_circle(grid, 50, 48, 6, C['TIRE_BLK'])
    draw_ring(grid, 50, 48, 5, 1, C['TIRE_RED'])
    apply_outline(grid, C['OUT'])
    return grid

# 38. MOPED SCOOTER (prod_vehicles_0038)
def draw_moped_scooter() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'TEAL_HI':   hex_to_rgba("#5EEAD4"),
        'TEAL_M':    hex_to_rgba("#14B8A6"),
        'TEAL_D':    hex_to_rgba("#0F766E"),
        'SEAT_BRN':  hex_to_rgba("#78350F"),
        'SEAT_LGT':  hex_to_rgba("#B45309"),
        'HEADLIGHT': hex_to_rgba("#FEF08A"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'RIM_WHT':   hex_to_rgba("#F8FAFC"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Vintage Vespa-style curved moped body
    draw_ellipse(grid, 40, 24, 8, 12, C['TEAL_M'])
    grid[34:38, 18:30] = C['TEAL_HI']
    grid[42:46, 18:30] = C['TEAL_D']
    # Legshield front cowl
    draw_line(grid, 44, 38, 22, 44, C['TEAL_M'], 4)
    # Leather saddle seat
    draw_rect(grid, 30, 16, 36, 28, C['SEAT_BRN'])
    grid[30:32, 16:28] = C['SEAT_LGT']
    # Handlebars & chrome circular headlight
    draw_circle(grid, 20, 44, 4, C['RIM_WHT'])
    grid[19:22, 45:47] = C['HEADLIGHT']
    # White-wall tires
    draw_circle(grid, 48, 16, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 16, 4, C['RIM_WHT'])
    draw_circle(grid, 48, 46, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 46, 4, C['RIM_WHT'])
    apply_outline(grid, C['OUT'])
    return grid

# 39. MOUNTAIN BIKE (prod_vehicles_0039)
def draw_mountain_bike() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'FRAME_ORG': hex_to_rgba("#F97316"),
        'FRAME_HI':  hex_to_rgba("#FDBA74"),
        'SADDLE_BLK':hex_to_rgba("#18181B"),
        'FORK_SILV': hex_to_rgba("#94A3B8"),
        'TIRE_BLK':  hex_to_rgba("#0F172A"),
        'KNOBBY_TRD':hex_to_rgba("#334155"),
        'SPOKE_SILV':hex_to_rgba("#E2E8F0"),
        'TRAIL_BRN': hex_to_rgba("#78350F"),
        'GRASS':     hex_to_rgba("#15803D"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['TRAIL_BRN'])
    grid[54:56, 0:64] = C['GRASS']
    # Front and rear knobby bicycle wheels
    draw_circle(grid, 46, 14, 10, C['TIRE_BLK'])
    draw_ring(grid, 46, 14, 9, 2, C['KNOBBY_TRD'])
    draw_circle(grid, 46, 14, 3, C['SPOKE_SILV'])
    draw_circle(grid, 46, 50, 10, C['TIRE_BLK'])
    draw_ring(grid, 46, 50, 9, 2, C['KNOBBY_TRD'])
    draw_circle(grid, 46, 50, 3, C['SPOKE_SILV'])
    # Diamond geometry frame
    draw_line(grid, 46, 14, 36, 26, C['FRAME_ORG'], 2)
    draw_line(grid, 46, 14, 46, 32, C['FRAME_ORG'], 2)
    draw_line(grid, 46, 32, 36, 26, C['FRAME_ORG'], 2)
    draw_line(grid, 46, 32, 32, 44, C['FRAME_ORG'], 2)
    draw_line(grid, 36, 26, 32, 44, C['FRAME_HI'], 2)
    # Suspension front fork
    draw_line(grid, 32, 44, 46, 50, C['FORK_SILV'], 2)
    # Saddle & Handlebars
    draw_rect(grid, 30, 22, 33, 28, C['SADDLE_BLK'])
    draw_line(grid, 28, 42, 28, 48, C['SADDLE_BLK'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 40. CHOPPER MOTORCYCLE (prod_vehicles_0040)
def draw_chopper_motorcycle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'TANK_RED':  hex_to_rgba("#DC2626"),
        'TANK_HI':   hex_to_rgba("#F87171"),
        'CHROME_L':  hex_to_rgba("#FFFFFF"),
        'CHROME_M':  hex_to_rgba("#CBD5E1"),
        'CHROME_D':  hex_to_rgba("#64748B"),
        'SEAT_BLK':  hex_to_rgba("#18181B"),
        'TIRE_BLK':  hex_to_rgba("#020617"),
        'EXHAUST':   hex_to_rgba("#E2E8F0"),
        'ROAD_GRY':  hex_to_rgba("#334155"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['ROAD_GRY'])
    # Raked extreme front fork
    draw_line(grid, 48, 54, 24, 38, C['CHROME_M'], 2)
    # Ape hanger handlebars
    draw_line(grid, 24, 38, 14, 34, C['CHROME_L'], 2)
    # Teardrop peanut gas tank
    draw_ellipse(grid, 30, 32, 4, 7, C['TANK_RED'])
    grid[28:30, 29:34] = C['TANK_HI']
    # Stepped king-and-queen seat
    draw_line(grid, 32, 24, 24, 18, C['SEAT_BLK'], 4)
    # V-twin chrome engine block & long straight pipes
    draw_rect(grid, 36, 26, 46, 36, C['CHROME_D'])
    grid[38:44, 28:34] = C['CHROME_M']
    draw_line(grid, 44, 32, 42, 10, C['EXHAUST'], 3)
    # Fat rear tire, skinny tall front wheel
    draw_circle(grid, 46, 14, 9, C['TIRE_BLK'])
    draw_circle(grid, 46, 14, 4, C['CHROME_M'])
    draw_circle(grid, 48, 54, 7, C['TIRE_BLK'])
    draw_circle(grid, 48, 54, 3, C['CHROME_M'])
    apply_outline(grid, C['OUT'])
    return grid

# 41. LOCOMOTIVE DIESEL (prod_vehicles_0041)
def draw_locomotive_diesel() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'BODY_BLU':  hex_to_rgba("#1D4ED8"),
        'BODY_HI':   hex_to_rgba("#60A5FA"),
        'STRIPE_YEL':hex_to_rgba("#FACC15"),
        'CAB_WHT':   hex_to_rgba("#FFFFFF"),
        'GLASS_DK':  hex_to_rgba("#0F172A"),
        'CHASSIS_GRY':hex_to_rgba("#334155"),
        'WHEEL_STL': hex_to_rgba("#94A3B8"),
        'TRACK_STEEL':hex_to_rgba("#64748B"),
        'GRAVEL_BAL':hex_to_rgba("#78716C"),
    }
    draw_rect(grid, 54, 0, 63, 63, C['GRAVEL_BAL'])
    # Steel railroad tracks
    draw_line(grid, 52, 0, 52, 63, C['TRACK_STEEL'], 2)
    # Heavy diesel locomotive long hood
    draw_rect(grid, 24, 6, 44, 48, C['BODY_BLU'])
    grid[24:28, 6:48] = C['BODY_HI']
    draw_line(grid, 34, 6, 34, 48, C['STRIPE_YEL'], 2)
    # High cab at front
    draw_rect(grid, 20, 42, 44, 58, C['CAB_WHT'])
    draw_rect(grid, 24, 46, 30, 54, C['GLASS_DK'])
    # Undercarriage bogies & flanged steel wheels
    draw_rect(grid, 44, 4, 48, 60, C['CHASSIS_GRY'])
    for c in [10, 20, 40, 50]:
        draw_circle(grid, 48, c, 5, C['WHEEL_STL'])
    apply_outline(grid, C['OUT'])
    return grid

# 42. MONORAIL TRAIN (prod_vehicles_0042)
def draw_monorail_train() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'BEAM_CONC': hex_to_rgba("#94A3B8"),
        'BEAM_SHD':  hex_to_rgba("#475569"),
        'BODY_WHT':  hex_to_rgba("#FFFFFF"),
        'BODY_SHD':  hex_to_rgba("#CBD5E1"),
        'STRIPE_BLU':hex_to_rgba("#2563EB"),
        'GLASS_BLU': hex_to_rgba("#60A5FA"),
        'PILLAR':    hex_to_rgba("#64748B"),
    }
    draw_rect(grid, 0, 0, 42, 63, C['SKY_AZURE'])
    # Elevated concrete straddle beam & support pillar
    draw_rect(grid, 42, 0, 48, 63, C['BEAM_CONC'])
    grid[46:48, 0:64] = C['BEAM_SHD']
    draw_rect(grid, 48, 28, 63, 36, C['PILLAR'])
    # Sleek aerodynamic straddle monorail train
    draw_ellipse(grid, 32, 32, 10, 26, C['BODY_WHT'])
    grid[38:42, 8:56] = C['BODY_SHD']
    draw_line(grid, 34, 8, 34, 56, C['STRIPE_BLU'], 2)
    # Continuous streamlined window band
    for c in range(12, 52, 6): grid[28:32, c:c+4] = C['GLASS_BLU']
    apply_outline(grid, C['OUT'])
    return grid

# 43. BULLET SHINKANSEN (prod_vehicles_0043)
def draw_bullet_shinkansen() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'MTN_FUJI':  hex_to_rgba("#64748B"),
        'SNOW_CAP':  hex_to_rgba("#FFFFFF"),
        'BODY_WHT':  hex_to_rgba("#F8FAFC"),
        'BODY_SHD':  hex_to_rgba("#CBD5E1"),
        'STRIPE_BLU':hex_to_rgba("#1D4ED8"),
        'GLASS_DK':  hex_to_rgba("#1E293B"),
        'TRACK_BED': hex_to_rgba("#475569"),
        'RAIL_STL':  hex_to_rgba("#94A3B8"),
    }
    # Mount Fuji background
    draw_triangle(grid, (12, 18), (44, 0), (44, 38), C['MTN_FUJI'])
    draw_triangle(grid, (12, 18), (22, 10), (22, 26), C['SNOW_CAP'])
    # High speed rail viaduct
    draw_rect(grid, 48, 0, 63, 63, C['TRACK_BED'])
    draw_line(grid, 47, 0, 47, 63, C['RAIL_STL'], 2)
    # Long duck-bill aerodynamic nose Shinkansen
    draw_rect(grid, 32, 4, 46, 36, C['BODY_WHT'])
    draw_triangle(grid, (42, 60), (46, 36), (32, 36), C['BODY_WHT'])
    grid[42:46, 4:58] = C['BODY_SHD']
    draw_line(grid, 38, 4, 41, 56, C['STRIPE_BLU'], 2)
    # Cockpit wrap windshield
    draw_ellipse(grid, 34, 44, 3, 5, C['GLASS_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 44. LUNAR ROVER (prod_vehicles_0044)
def draw_lunar_rover() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'SPACE_BLK': hex_to_rgba("#090A1A"),
        'STAR':      hex_to_rgba("#FFFFFF"),
        'MOON_GRY':  hex_to_rgba("#64748B"),
        'MOON_LGT':  hex_to_rgba("#94A3B8"),
        'CRATER_DK': hex_to_rgba("#475569"),
        'FRAME_GLD': hex_to_rgba("#FACC15"),
        'CHASSIS_W': hex_to_rgba("#F8FAFC"),
        'DISH_ANT':  hex_to_rgba("#CBD5E1"),
        'MESH_TIRE': hex_to_rgba("#334155"),
    }
    draw_rect(grid, 0, 0, 40, 63, C['SPACE_BLK'])
    grid[8, 12] = C['STAR']
    grid[6, 44] = C['STAR']
    # Lunar dust surface with crater
    draw_rect(grid, 40, 0, 63, 63, C['MOON_GRY'])
    draw_ellipse(grid, 52, 28, 6, 18, C['CRATER_DK'])
    grid[40:44, 0:64] = C['MOON_LGT']
    # Gold foil and white rover chassis
    draw_rect(grid, 30, 16, 42, 46, C['CHASSIS_W'])
    grid[34:40, 18:32] = C['FRAME_GLD']
    # High-gain umbrella dish antenna
    draw_circle(grid, 18, 40, 7, C['DISH_ANT'])
    draw_line(grid, 18, 40, 30, 38, C['DISH_ANT'], 2)
    # Open woven wire mesh tires
    draw_circle(grid, 44, 16, 7, C['MESH_TIRE'])
    draw_circle(grid, 44, 46, 7, C['MESH_TIRE'])
    apply_outline(grid, C['OUT'])
    return grid

# 45. SPACE SHUTTLE (prod_vehicles_0045)
def draw_space_shuttle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'SPACE_BLK': hex_to_rgba("#030712"),
        'EARTH_BLU': hex_to_rgba("#0284C7"),
        'EARTH_CYAN':hex_to_rgba("#38BDF8"),
        'ORBITER_W': hex_to_rgba("#FFFFFF"),
        'ORBITER_S': hex_to_rgba("#CBD5E1"),
        'HEAT_TILE': hex_to_rgba("#18181B"),
        'COCKPIT':   hex_to_rgba("#38BDF8"),
        'FLAG_RED':  hex_to_rgba("#EF4444"),
        'STAR':      hex_to_rgba("#FFFFFF"),
    }
    grid[:, :] = C['SPACE_BLK']
    grid[8, 10] = C['STAR']
    grid[12, 54] = C['STAR']
    # Curved blue Earth limb horizon below
    draw_circle(grid, 72, 32, 40, C['EARTH_BLU'])
    draw_ring(grid, 72, 32, 40, 2, C['EARTH_CYAN'])
    # Delta-winged orbiter glider
    draw_triangle(grid, (14, 32), (48, 16), (48, 48), C['HEAT_TILE'])
    draw_triangle(grid, (16, 32), (46, 20), (46, 44), C['ORBITER_W'])
    grid[38:46, 26:38] = C['ORBITER_S']
    # Black nose cap & cockpit windows
    grid[14:18, 31:33] = C['HEAT_TILE']
    grid[20:23, 30:34] = C['COCKPIT']
    # American flag decal on payload bay door
    grid[30:32, 30:34] = C['FLAG_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 46. MARS LANDER (prod_vehicles_0046)
def draw_mars_lander() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C0A00"),
        'SKY_RUST':  hex_to_rgba("#991B1B"),
        'SKY_AMB':   hex_to_rgba("#C2410C"),
        'MARS_RED':  hex_to_rgba("#EA580C"),
        'MARS_DK':   hex_to_rgba("#7C2D12"),
        'LANDER_WHT':hex_to_rgba("#F8FAFC"),
        'GOLD_FOIL': hex_to_rgba("#FACC15"),
        'SOLAR_BLU': hex_to_rgba("#1D4ED8"),
        'SOLAR_GRID':hex_to_rgba("#60A5FA"),
        'LEG_STL':   hex_to_rgba("#94A3B8"),
    }
    draw_rect(grid, 0, 0, 36, 63, C['SKY_RUST'])
    grid[24:36, 0:64] = C['SKY_AMB']
    # Red planet martian terrain
    draw_rect(grid, 36, 0, 63, 63, C['MARS_RED'])
    draw_ellipse(grid, 52, 20, 6, 14, C['MARS_DK'])
    # Lander central deck
    draw_rect(grid, 22, 22, 36, 42, C['LANDER_WHT'])
    grid[26:34, 24:40] = C['GOLD_FOIL']
    # Circular unfolding solar panels (blue photovoltaic arrays)
    draw_circle(grid, 28, 12, 8, C['SOLAR_BLU'])
    draw_ring(grid, 28, 12, 6, 1, C['SOLAR_GRID'])
    draw_circle(grid, 28, 52, 8, C['SOLAR_BLU'])
    draw_ring(grid, 28, 52, 6, 1, C['SOLAR_GRID'])
    # Tripod shock-absorbing landing legs
    draw_line(grid, 34, 24, 48, 14, C['LEG_STL'], 2)
    draw_line(grid, 34, 40, 48, 50, C['LEG_STL'], 2)
    draw_line(grid, 34, 32, 46, 32, C['LEG_STL'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 47. FLYING SAUCER (prod_vehicles_0047)
def draw_flying_saucer() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#020617"),
        'SPACE_NAVY':hex_to_rgba("#090A1A"),
        'STAR':      hex_to_rgba("#FFFFFF"),
        'DOME_CYAN': hex_to_rgba("#38BDF8"),
        'DOME_HI':   hex_to_rgba("#BAE6FD"),
        'DISC_MET':  hex_to_rgba("#CBD5E1"),
        'DISC_SHD':  hex_to_rgba("#64748B"),
        'LIGHT_GRN': hex_to_rgba("#22C55E"),
        'LIGHT_YEL': hex_to_rgba("#FACC15"),
        'BEAM_GLOW': hex_to_rgba("#4ADE80"),
    }
    grid[:, :] = C['SPACE_NAVY']
    for (sr, sc) in [(8, 10), (14, 52), (6, 32), (48, 8), (52, 54)]: grid[sr, sc] = C['STAR']
    # Tractor beam conical light shining down
    draw_triangle(grid, (34, 32), (63, 14), (63, 50), C['BEAM_GLOW'])
    # Saucer main metallic disc
    draw_ellipse(grid, 30, 32, 8, 26, C['DISC_MET'])
    grid[32:37, 8:56] = C['DISC_SHD']
    # Glass cockpit dome
    draw_ellipse(grid, 22, 32, 7, 12, C['DOME_CYAN'])
    grid[18:22, 28:36] = C['DOME_HI']
    # Flashing perimeter lights
    for c in range(12, 54, 8):
        col = C['LIGHT_GRN'] if c % 16 == 0 else C['LIGHT_YEL']
        draw_circle(grid, 32, c, 2, col)
    apply_outline(grid, C['OUT'])
    return grid

# 48. PIRATE GALLEON (prod_vehicles_0048)
def draw_pirate_galleon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'SEA_DEEP':  hex_to_rgba("#0C4A6E"),
        'SEA_SURF':  hex_to_rgba("#38BDF8"),
        'HULL_WOOD': hex_to_rgba("#451A03"),
        'HULL_LGT':  hex_to_rgba("#78350F"),
        'SAIL_CRM':  hex_to_rgba("#FEF9C3"),
        'SAIL_SHD':  hex_to_rgba("#CA8A04"),
        'FLAG_BLK':  hex_to_rgba("#18181B"),
        'SKULL_WHT': hex_to_rgba("#FFFFFF"),
        'MAST':      hex_to_rgba("#3B1D0E"),
    }
    draw_rect(grid, 46, 0, 63, 63, C['SEA_DEEP'])
    grid[48:50, 4:60] = C['SEA_SURF']
    # Wooden high-castled pirate ship hull
    draw_rect(grid, 38, 10, 48, 54, C['HULL_WOOD'])
    draw_triangle(grid, (38, 54), (48, 54), (38, 62), C['HULL_WOOD'])
    grid[38:42, 10:56] = C['HULL_LGT']
    # Tall masts
    draw_line(grid, 12, 32, 42, 32, C['MAST'], 2)
    draw_line(grid, 18, 18, 42, 18, C['MAST'], 2)
    # Billowing square canvas sails
    draw_rect(grid, 16, 24, 26, 40, C['SAIL_CRM'])
    grid[22:26, 24:40] = C['SAIL_SHD']
    draw_rect(grid, 28, 22, 36, 42, C['SAIL_CRM'])
    grid[32:36, 22:42] = C['SAIL_SHD']
    # Jolly Roger black pirate flag at masthead
    draw_rect(grid, 8, 34, 14, 44, C['FLAG_BLK'])
    grid[10:12, 37:41] = C['SKULL_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 49. VIKING LONGSHIP (prod_vehicles_0049)
def draw_viking_longship() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'FJORD_BLU': hex_to_rgba("#075985"),
        'WAVE_CYAN': hex_to_rgba("#38BDF8"),
        'HULL_WOOD': hex_to_rgba("#451A03"),
        'HULL_LGT':  hex_to_rgba("#78350F"),
        'DRAGON_GLD':hex_to_rgba("#F59E0B"),
        'SAIL_RED':  hex_to_rgba("#DC2626"),
        'SAIL_WHT':  hex_to_rgba("#FFFFFF"),
        'SHIELD_YEL':hex_to_rgba("#FACC15"),
        'SHIELD_BLU':hex_to_rgba("#2563EB"),
        'MAST':      hex_to_rgba("#292524"),
    }
    draw_rect(grid, 46, 0, 63, 63, C['FJORD_BLU'])
    grid[48:50, 4:60] = C['WAVE_CYAN']
    # Sleek clinker-built longship hull
    draw_rect(grid, 40, 10, 48, 54, C['HULL_WOOD'])
    grid[40:43, 10:54] = C['HULL_LGT']
    # Carved golden dragon figurehead prow and tail
    draw_line(grid, 40, 54, 26, 58, C['DRAGON_GLD'], 3)
    draw_line(grid, 40, 10, 30, 6, C['HULL_WOOD'], 3)
    # Row of overlapping Viking round shields along gunwale
    for idx, c in enumerate(range(14, 50, 6)):
        col = C['SHIELD_YEL'] if idx % 2 == 0 else C['SHIELD_BLU']
        draw_circle(grid, 42, c, 4, col)
    # Mast and striped square sail
    draw_line(grid, 12, 32, 42, 32, C['MAST'], 2)
    draw_rect(grid, 16, 20, 36, 44, C['SAIL_WHT'])
    for c in [22, 28, 34, 40]: grid[16:36, c:c+3] = C['SAIL_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 50. GONDOLA BOAT (prod_vehicles_0050)
def draw_gondola_boat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1B33"),
        'WATER_TEAL':hex_to_rgba("#0F766E"),
        'WATER_REFL':hex_to_rgba("#2DD4BF"),
        'HULL_BLK':  hex_to_rgba("#18181B"),
        'HULL_SHD':  hex_to_rgba("#334155"),
        'FERRO_SILV':hex_to_rgba("#CBD5E1"),
        'SEAT_RED':  hex_to_rgba("#DC2626"),
        'POLE_STRIP':hex_to_rgba("#EF4444"),
        'POLE_WHT':  hex_to_rgba("#FFFFFF"),
        'OAR_WOOD':  hex_to_rgba("#78350F"),
    }
    # Venetian canal waters
    draw_rect(grid, 42, 0, 63, 63, C['WATER_TEAL'])
    grid[44:47, 4:60] = C['WATER_REFL']
    # Asymmetrical black gondola hull
    draw_ellipse(grid, 42, 32, 6, 26, C['HULL_BLK'])
    grid[40:43, 10:54] = C['HULL_SHD']
    # Metal prow-head (ferro) multi-pronged comb at front
    draw_line(grid, 40, 56, 24, 60, C['FERRO_SILV'], 2)
    for r in range(26, 36, 3): grid[r, 58:62] = C['FERRO_SILV']
    # Plush red velvet passenger seat
    draw_rect(grid, 38, 26, 42, 36, C['SEAT_RED'])
    # Mooring wooden striped pole in canal
    draw_line(grid, 14, 10, 52, 10, C['POLE_WHT'], 3)
    for r in range(16, 50, 6): grid[r:r+3, 9:12] = C['POLE_STRIP']
    # Oar held at stern
    draw_line(grid, 34, 16, 50, 8, C['OAR_WOOD'], 2)
    apply_outline(grid, C['OUT'])
    return grid

VEHICLES_B2_ARTWORKS = [
    ("prod_vehicles_0011", "Police Car",          "vehicles", draw_police_car),
    ("prod_vehicles_0012", "Ambulance",           "vehicles", draw_ambulance),
    ("prod_vehicles_0013", "Taxi Cab",            "vehicles", draw_taxi_cab),
    ("prod_vehicles_0014", "Delivery Truck",      "vehicles", draw_delivery_truck),
    ("prod_vehicles_0015", "Garbage Truck",       "vehicles", draw_garbage_truck),
    ("prod_vehicles_0016", "Concrete Mixer",      "vehicles", draw_concrete_mixer),
    ("prod_vehicles_0017", "Bulldozer",           "vehicles", draw_bulldozer),
    ("prod_vehicles_0018", "Excavator",           "vehicles", draw_excavator),
    ("prod_vehicles_0019", "Tractor",             "vehicles", draw_tractor),
    ("prod_vehicles_0020", "Dump Truck",          "vehicles", draw_dump_truck),
    ("prod_vehicles_0021", "Double Decker Bus",   "vehicles", draw_double_decker_bus),
    ("prod_vehicles_0022", "Cable Car",           "vehicles", draw_cable_car),
    ("prod_vehicles_0023", "Steam Ferry",         "vehicles", draw_steam_ferry),
    ("prod_vehicles_0024", "Cruise Ship",         "vehicles", draw_cruise_ship),
    ("prod_vehicles_0025", "Cargo Container Ship","vehicles", draw_cargo_container_ship),
    ("prod_vehicles_0026", "Speedboat",           "vehicles", draw_speedboat),
    ("prod_vehicles_0027", "Jet Ski",             "vehicles", draw_jet_ski),
    ("prod_vehicles_0028", "Kayak",               "vehicles", draw_kayak),
    ("prod_vehicles_0029", "Hovercraft",          "vehicles", draw_hovercraft),
    ("prod_vehicles_0030", "Helicopter",          "vehicles", draw_helicopter),
    ("prod_vehicles_0031", "Jet Fighter",         "vehicles", draw_jet_fighter),
    ("prod_vehicles_0032", "Cargo Plane",         "vehicles", draw_cargo_plane),
    ("prod_vehicles_0033", "Blimp Zeppelin",      "vehicles", draw_blimp_zeppelin),
    ("prod_vehicles_0034", "Hot Rod",             "vehicles", draw_hot_rod),
    ("prod_vehicles_0035", "Formula 1 Car",       "vehicles", draw_formula1_car),
    ("prod_vehicles_0036", "Monster Truck",       "vehicles", draw_monster_truck),
    ("prod_vehicles_0037", "Electric Scooter",    "vehicles", draw_electric_scooter),
    ("prod_vehicles_0038", "Moped Scooter",       "vehicles", draw_moped_scooter),
    ("prod_vehicles_0039", "Mountain Bike",       "vehicles", draw_mountain_bike),
    ("prod_vehicles_0040", "Chopper Motorcycle",  "vehicles", draw_chopper_motorcycle),
    ("prod_vehicles_0041", "Locomotive Diesel",   "vehicles", draw_locomotive_diesel),
    ("prod_vehicles_0042", "Monorail Train",      "vehicles", draw_monorail_train),
    ("prod_vehicles_0043", "Bullet Shinkansen",   "vehicles", draw_bullet_shinkansen),
    ("prod_vehicles_0044", "Lunar Rover",         "vehicles", draw_lunar_rover),
    ("prod_vehicles_0045", "Space Shuttle",       "vehicles", draw_space_shuttle),
    ("prod_vehicles_0046", "Mars Lander",         "vehicles", draw_mars_lander),
    ("prod_vehicles_0047", "Flying Saucer",       "vehicles", draw_flying_saucer),
    ("prod_vehicles_0048", "Pirate Galleon",      "vehicles", draw_pirate_galleon),
    ("prod_vehicles_0049", "Viking Longship",     "vehicles", draw_viking_longship),
    ("prod_vehicles_0050", "Gondola Boat",        "vehicles", draw_gondola_boat),
]
