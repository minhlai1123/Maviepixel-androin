"""
Vehicles category artwork generators (prod_vehicles_0001 to prod_vehicles_0005).
"""

import numpy as np
from .common import hex_to_rgba, apply_outline, draw_ellipse, draw_rect

# 1. RETRO CAMPER VAN (prod_vehicles_0001)
def draw_camper_van() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#14181E"),
        'WHT':     hex_to_rgba("#FFFFFF"),
        'CRM':     hex_to_rgba("#F2EEE6"),
        'CRM_SHD': hex_to_rgba("#D2CCC2"),
        'TEAL_L':  hex_to_rgba("#2DD4BF"),
        'TEAL_M':  hex_to_rgba("#0D9488"),
        'CHROME':  hex_to_rgba("#E2E8F0"),
        'CHROME_D':hex_to_rgba("#94A3B8"),
        'GLASS_L': hex_to_rgba("#7DD3FC"),
        'GLASS_D': hex_to_rgba("#0284C7"),
        'HEADLGT': hex_to_rgba("#FDE047"),
        'AMBER':   hex_to_rgba("#F97316"),
        'SURF_COR':hex_to_rgba("#FB7185"),
        'TIRE_BLK':hex_to_rgba("#1E293B")
    }
    for r in range(12, 16):
        for c in range(14, 52):
            if (c - 33)**2 / 380.0 + (r - 14)**2 / 4.0 <= 1.0:
                grid[r, c] = C['SURF_COR']
                if r == 13: grid[r, c] = C['WHT']
    for c in [22, 33, 44]:
        for r in range(16, 20): grid[r, c] = C['CHROME']

    for r in range(19, 51):
        for c in range(8, 56):
            if c < 12 and r < 25 and (12 - c) + (25 - r) > 7: continue
            if c > 52 and r < 25 and (c - 52) + (25 - r) > 6: continue
            if r <= 22: grid[r, c] = C['WHT']
            elif r <= 34: grid[r, c] = C['CRM']
            elif r <= 42: grid[r, c] = C['TEAL_L']
            else: grid[r, c] = C['TEAL_M']

    for r in range(24, 32):
        for c in range(11, 18): grid[r, c] = C['GLASS_D'] if (r + c) % 3 == 0 else C['GLASS_L']
        for c in range(21, 33): grid[r, c] = C['GLASS_D'] if (r + c) % 3 == 0 else C['GLASS_L']
        for c in range(36, 48): grid[r, c] = C['GLASS_D'] if (r + c) % 3 == 0 else C['GLASS_L']

    for c in range(8, 16):
        vr = 34 + (c - 8)
        if vr < 50:
            grid[vr, c] = C['CRM']
            grid[vr+1, c] = C['CRM']

    for r in range(38, 42):
        for c in range(8, 12): grid[r, c] = C['HEADLGT']
    grid[39, 9] = C['WHT']
    grid[43, 9:11] = C['AMBER']

    wheels = [(49, 21), (49, 47)]
    for wr, wc in wheels:
        for r in range(wr - 6, wr + 7):
            for c in range(wc - 6, wc + 7):
                dist2 = (r - wr)**2 + (c - wc)**2
                if dist2 <= 36: grid[r, c] = C['TIRE_BLK']
                if dist2 <= 16: grid[r, c] = C['CHROME']
                if dist2 <= 4: grid[r, c] = C['CHROME_D']

    for r in range(46, 49):
        for c in range(6, 10): grid[r, c] = C['CHROME']
        for c in range(54, 58): grid[r, c] = C['CHROME']

    grid[34, 12:54] = C['CHROME']
    apply_outline(grid, C['OUT'])
    return grid

# 2. CLASSIC VESPA (prod_vehicles_0002)
def draw_classic_vespa() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#141E19"),
        'MINT_L':   hex_to_rgba("#A7F3D0"),
        'MINT_M':   hex_to_rgba("#34D399"),
        'MINT_D':   hex_to_rgba("#059669"),
        'SEAT_L':   hex_to_rgba("#D97706"),
        'SEAT_D':   hex_to_rgba("#78350F"),
        'CHROME_L': hex_to_rgba("#FFFFFF"),
        'CHROME_M': hex_to_rgba("#E2E8F0"),
        'CHROME_D': hex_to_rgba("#64748B"),
        'HEADLGT':  hex_to_rgba("#FEF08A"),
        'TIRE_BLK': hex_to_rgba("#1E293B"),
        'TIRE_WHT': hex_to_rgba("#F8FAFC"),
        'SHADOW':   hex_to_rgba("#064E3B")
    }
    # Scooter facing left
    # Front wheel at (48, 16), Rear wheel at (48, 48)
    for wr, wc in [(48, 16), (48, 48)]:
        draw_ellipse(grid, wr, wc, 7, 7, C['TIRE_BLK'])
        draw_ellipse(grid, wr, wc, 5, 5, C['TIRE_WHT'])
        draw_ellipse(grid, wr, wc, 3, 3, C['CHROME_M'])
        grid[wr, wc] = C['CHROME_D']

    # Curved Rear Engine Fairing (r=32..48, c=34..54)
    draw_ellipse(grid, 40, 44, 10, 12, C['MINT_M'])
    draw_ellipse(grid, 38, 44, 7, 10, C['MINT_L'])
    grid[45:49, 36:52] = C['MINT_D']

    # Footboard (r=46..49, c=20..38)
    draw_rect(grid, 46, 20, 48, 38, C['MINT_D'])
    grid[46, 20:38] = C['CHROME_M']

    # Front Legshield (slanted r=24..46, c=16..26)
    for r in range(24, 46):
        t = (r - 24) / 22.0
        c_start = int(22 - t * 4)
        for c in range(c_start, c_start + 6):
            grid[r, c] = C['MINT_L'] if c == c_start else C['MINT_M']

    # Handlebar & Headlamp (r=16..24, c=18..24)
    draw_rect(grid, 20, 20, 26, 22, C['CHROME_M'])
    draw_ellipse(grid, 18, 20, 4, 4, C['MINT_M'])
    # Chrome Headlamp facing left
    draw_ellipse(grid, 18, 16, 3, 3, C['CHROME_M'])
    draw_ellipse(grid, 18, 15, 2, 2, C['HEADLGT'])
    grid[17, 15] = C['CHROME_L']

    # Brown Leather Saddle (r=30..34, c=30..46)
    draw_ellipse(grid, 32, 38, 3, 8, C['SEAT_L'])
    grid[33:35, 30:46] = C['SEAT_D']

    apply_outline(grid, C['OUT'])
    return grid

# 3. STEAM LOCOMOTIVE (prod_vehicles_0003)
def draw_steam_locomotive() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0F172A"),
        'IRON_BLK': hex_to_rgba("#1E293B"),
        'IRON_LGT': hex_to_rgba("#475569"),
        'CAB_RED':  hex_to_rgba("#DC2626"),
        'CAB_DRK':  hex_to_rgba("#991B1B"),
        'BRASS_L':  hex_to_rgba("#FDE047"),
        'BRASS_M':  hex_to_rgba("#CA8A04"),
        'GOLD_LAMP':hex_to_rgba("#FEF08A"),
        'STEAM_W':  hex_to_rgba("#FFFFFF"),
        'STEAM_G':  hex_to_rgba("#CBD5E1"),
        'WHEEL_RED':hex_to_rgba("#EF4444"),
        'ROD_SILV': hex_to_rgba("#E2E8F0"),
        'TRACK':    hex_to_rgba("#64748B"),
        'FIRE_GLW': hex_to_rgba("#F97316")
    }
    # Puffing Steam billowing from smokestack (r=4..22, c=10..38)
    draw_ellipse(grid, 8, 24, 6, 8, C['STEAM_W'])
    draw_ellipse(grid, 12, 18, 5, 6, C['STEAM_G'])
    draw_ellipse(grid, 10, 32, 5, 7, C['STEAM_W'])
    draw_ellipse(grid, 6, 38, 4, 6, C['STEAM_G'])

    # Track at bottom (r=56..58, c=0..64)
    draw_rect(grid, 56, 0, 58, 63, C['TRACK'])

    # Driver Cab on right (r=22..46, c=42..58)
    draw_rect(grid, 22, 42, 46, 58, C['CAB_RED'])
    draw_rect(grid, 20, 40, 23, 60, C['CAB_DRK']) # roof
    # Cab Window
    draw_rect(grid, 26, 46, 32, 52, C['GOLD_LAMP'])
    grid[28:32, 48:52] = C['FIRE_GLW']

    # Cylindrical Boiler (r=26..44, c=16..42)
    draw_rect(grid, 26, 16, 44, 42, C['IRON_BLK'])
    grid[27:31, 16:42] = C['IRON_LGT']
    # Brass boiler bands
    for bc in [22, 30, 38]:
        grid[26:45, bc] = C['BRASS_L']
        grid[26:45, bc+1] = C['BRASS_M']

    # Smokestack (r=16..26, c=18..22)
    draw_rect(grid, 18, 18, 26, 22, C['IRON_BLK'])
    draw_rect(grid, 16, 16, 18, 24, C['BRASS_M'])

    # Front Cowcatcher grill (r=44..54, c=6..16)
    for r in range(46, 55):
        w = (r - 46) * 1.5
        draw_rect(grid, r, int(16 - w), r, 16, C['CAB_RED'])

    # Big Front Golden Headlamp (r=32..36, c=12..16)
    draw_rect(grid, 32, 12, 36, 16, C['BRASS_M'])
    draw_ellipse(grid, 34, 12, 2, 2, C['GOLD_LAMP'])

    # Drive Wheels (3 large wheels at c=22, 34, 46, r=50)
    for wc in [22, 34, 46]:
        draw_ellipse(grid, 50, wc, 6, 6, C['WHEEL_RED'])
        draw_ellipse(grid, 50, wc, 2, 2, C['BRASS_L'])
    # Connecting Rod
    draw_rect(grid, 51, 20, 52, 48, C['ROD_SILV'])

    apply_outline(grid, C['OUT'])
    return grid

# 4. VINTAGE BIPLANE (prod_vehicles_0004)
def draw_vintage_biplane() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1E1B18"),
        'SKY_BL':   hex_to_rgba("#BAE6FD"),
        'CLOUD':    hex_to_rgba("#FFFFFF"),
        'PLANE_Y':  hex_to_rgba("#FBBF24"),
        'PLANE_BR': hex_to_rgba("#F59E0B"),
        'PLANE_D':  hex_to_rgba("#D97706"),
        'STRUT':    hex_to_rgba("#78350F"),
        'CHROME':   hex_to_rgba("#E2E8F0"),
        'CHROME_D': hex_to_rgba("#94A3B8"),
        'PROP_BL':  hex_to_rgba("#38BDF8"),
        'TIRE':     hex_to_rgba("#1F2937"),
        'COCKPIT':  hex_to_rgba("#0F172A"),
        'SCARF_R':  hex_to_rgba("#EF4444")
    }
    # Soft sky & cloud backdrop
    draw_ellipse(grid, 18, 14, 8, 12, C['CLOUD'])
    draw_ellipse(grid, 46, 52, 7, 10, C['CLOUD'])

    # Aerobatic Biplane flying angled left-to-right
    # Fuselage (centered r=32, c=16..52)
    draw_ellipse(grid, 32, 32, 5, 18, C['PLANE_Y'])
    grid[33:36, 16:50] = C['PLANE_D']

    # Cockpit & pilot scarf
    draw_rect(grid, 27, 34, 30, 38, C['COCKPIT'])
    grid[28, 40:46] = C['SCARF_R']

    # Upper Wing (r=18..22, c=14..50)
    draw_rect(grid, 18, 14, 22, 50, C['PLANE_Y'])
    grid[21:23, 14:51] = C['PLANE_BR']

    # Lower Wing (r=36..40, c=18..46)
    draw_rect(grid, 36, 18, 40, 46, C['PLANE_Y'])
    grid[39:41, 18:47] = C['PLANE_D']

    # Wing Struts connecting top and bottom wings
    for sc in [20, 32, 44]:
        draw_rect(grid, 22, sc, 36, sc+1, C['STRUT'])

    # Tail Fin & Rudder (r=24..32, c=48..54)
    draw_rect(grid, 24, 48, 32, 53, C['PLANE_BR'])

    # Spinning Propeller Disc on Nose (c=14)
    draw_ellipse(grid, 32, 14, 10, 2, C['PROP_BL'])
    draw_ellipse(grid, 32, 14, 3, 3, C['CHROME'])

    # Landing Gear & Wheels (r=42..48, c=24..30)
    draw_rect(grid, 40, 25, 46, 26, C['STRUT'])
    draw_ellipse(grid, 46, 26, 3, 3, C['TIRE'])
    grid[46, 26] = C['CHROME']

    apply_outline(grid, C['OUT'])
    return grid

# 5. SAILBOAT (prod_vehicles_0005)
def draw_sailboat() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C1B33"),
        'SEA_DEEP': hex_to_rgba("#075985"),
        'SEA_MID':  hex_to_rgba("#0284C7"),
        'SEA_LGT':  hex_to_rgba("#38BDF8"),
        'SPRAY':    hex_to_rgba("#FFFFFF"),
        'HULL_L':   hex_to_rgba("#B45309"),
        'HULL_M':   hex_to_rgba("#92400E"),
        'HULL_D':   hex_to_rgba("#78350F"),
        'SAIL_W':   hex_to_rgba("#F8FAFC"),
        'SAIL_SH':  hex_to_rgba("#CBD5E1"),
        'MAST':     hex_to_rgba("#451A03"),
        'FLAG_R':   hex_to_rgba("#DC2626"),
        'SUN_AMB':  hex_to_rgba("#FDE68A")
    }
    # Warm horizon sun & sky
    draw_ellipse(grid, 18, 50, 8, 8, C['SUN_AMB'])

    # Ocean Waves (r=42..64)
    for r in range(42, 64):
        for c in range(64):
            grid[r, c] = C['SEA_DEEP'] if r > 50 else C['SEA_MID']
            if (r + c) % 5 == 0: grid[r, c] = C['SEA_LGT']

    # Wooden Hull (r=40..48, c=12..52)
    for r in range(40, 48):
        t = (r - 40) / 8.0
        c1 = int(12 + t * 4)
        c2 = int(52 - t * 4)
        for c in range(c1, c2):
            grid[r, c] = C['HULL_L'] if r == 40 else (C['HULL_D'] if r >= 45 else C['HULL_M'])

    # Tall Mast (r=8..40, c=32)
    draw_rect(grid, 8, 31, 40, 33, C['MAST'])
    # Pennant flag on mast top
    draw_rect(grid, 8, 34, 11, 40, C['FLAG_R'])

    # Main Mainsail (triangle left of mast: c=14..31, r=12..38)
    for r in range(12, 38):
        w = int((r - 12) * 0.65)
        for c in range(31 - w, 32):
            grid[r, c] = C['SAIL_W'] if c > 31 - w + 2 else C['SAIL_SH']

    # Jib Sail (triangle right of mast: c=33..48, r=16..38)
    for r in range(16, 38):
        w = int((r - 16) * 0.68)
        for c in range(33, 33 + w):
            grid[r, c] = C['SAIL_W'] if c < 33 + w - 2 else C['SAIL_SH']

    # White ocean spray around hull bow (c=10..18, r=42..46)
    for r, c in [(43, 11), (42, 12), (44, 13), (43, 15), (45, 16)]:
        grid[r, c] = C['SPRAY']

    apply_outline(grid, C['OUT'])
    return grid

# 6. YELLOW SCHOOL BUS (prod_vehicles_0006)
def draw_school_bus() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#1C1917"),
        'BUS_YEL':  hex_to_rgba("#FACC15"),
        'BUS_OR':   hex_to_rgba("#EAB308"),
        'BUS_D':    hex_to_rgba("#CA8A04"),
        'WIN_CY':   hex_to_rgba("#E0F2FE"),
        'WIN_D':    hex_to_rgba("#38BDF8"),
        'W_SPEC':   hex_to_rgba("#FFFFFF"),
        'STRIPE':   hex_to_rgba("#1E293B"),
        'STOP_RED': hex_to_rgba("#DC2626"),
        'TIRE_BLK': hex_to_rgba("#0F172A"),
        'HUB_SLV':  hex_to_rgba("#E2E8F0"),
        'ROAD_GRY': hex_to_rgba("#475569"),
        'ROAD_W':   hex_to_rgba("#CBD5E1")
    }
    # Asphalt Road at bottom (r=52..62, c=4..60)
    draw_rect(grid, 52, 4, 62, 60, C['ROAD_GRY'])
    grid[56, 8:20] = C['ROAD_W']
    grid[56, 28:40] = C['ROAD_W']
    grid[56, 48:60] = C['ROAD_W']

    # Bus Main Boxy Body (r=20..48, c=6..58)
    # Hood on right (r=28..48, c=48..58)
    draw_rect(grid, 20, 8, 48, 48, C['BUS_YEL'])
    draw_rect(grid, 28, 48, 48, 58, C['BUS_YEL'])
    grid[45:49, 8:58] = C['BUS_OR']

    # Black Rub Rail Stripes
    draw_rect(grid, 34, 8, 35, 58, C['STRIPE'])
    draw_rect(grid, 44, 8, 45, 58, C['STRIPE'])

    # Curved Yellow Roof
    draw_ellipse(grid, 20, 28, 3, 20, C['BUS_YEL'])
    grid[18, 12:46] = C['BUS_OR']

    # Row of Passenger Windows (r=24..32)
    windows = [(10, 16), (18, 24), (26, 32), (34, 40), (42, 48)]
    for wc1, wc2 in windows:
        draw_rect(grid, 24, wc1, 32, wc2, C['WIN_CY'])
        grid[24:33, wc2] = C['WIN_D']
        grid[25, wc1 + 1] = C['W_SPEC']

    # Windshield on right (r=24..32, c=48..52)
    draw_rect(grid, 24, 48, 32, 53, C['WIN_CY'])
    grid[25, 49] = C['W_SPEC']

    # Red Octagonal Stop Sign on left side (r=30..38, c=6..14)
    draw_ellipse(grid, 34, 10, 4, 4, C['STOP_RED'])
    grid[33:36, 9:12] = C['W_SPEC']

    # Front Headlight & Bumper
    grid[38:42, 57:59] = C['HUB_SLV']
    draw_rect(grid, 46, 56, 49, 59, C['STRIPE'])

    # Chunky Black Rubber Wheels (centers at (48, 18) and (48, 46), rad=7)
    draw_ellipse(grid, 48, 18, 7, 7, C['TIRE_BLK'])
    draw_ellipse(grid, 48, 18, 3, 3, C['HUB_SLV'])
    draw_ellipse(grid, 48, 46, 7, 7, C['TIRE_BLK'])
    draw_ellipse(grid, 48, 46, 3, 3, C['HUB_SLV'])

    apply_outline(grid, C['OUT'])
    return grid

# 7. FIRE ENGINE (prod_vehicles_0007)
def draw_fire_engine() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#180608"),
        'RED_BRT':  hex_to_rgba("#EF4444"),
        'RED_M':    hex_to_rgba("#DC2626"),
        'RED_D':    hex_to_rgba("#991B1B"),
        'WHT_STR':  hex_to_rgba("#FFFFFF"),
        'SILVER':   hex_to_rgba("#CBD5E1"),
        'SILVER_D': hex_to_rgba("#64748B"),
        'WIN_CY':   hex_to_rgba("#E0F2FE"),
        'LADDER_W': hex_to_rgba("#F1F5F9"),
        'BEACON_B': hex_to_rgba("#3B82F6"),
        'BEACON_Y': hex_to_rgba("#FACC15"),
        'TIRE_BLK': hex_to_rgba("#0F172A"),
        'ROAD':     hex_to_rgba("#334155")
    }
    # Road Ground Line (r=54..62, c=4..60)
    draw_rect(grid, 54, 4, 62, 60, C['ROAD'])

    # Fire Engine Body Chassis (r=26..50, c=6..58)
    # Cab at front-right (r=22..50, c=38..56)
    draw_rect(grid, 22, 38, 50, 56, C['RED_M'])
    # Back bed with equipment compartments (r=28..50, c=6..38)
    draw_rect(grid, 28, 6, 50, 38, C['RED_M'])
    grid[46:51, 6:57] = C['RED_D']

    # Crisp White reflective chevron stripe
    draw_rect(grid, 38, 6, 40, 56, C['WHT_STR'])

    # Cab Windows (r=24..34, c=42..54)
    draw_rect(grid, 24, 42, 34, 48, C['WIN_CY'])
    draw_rect(grid, 24, 50, 34, 55, C['WIN_CY'])

    # Emergency Light Beacon on Cab Roof (r=18..22, c=44..50)
    draw_rect(grid, 18, 44, 21, 47, C['RED_BRT'])
    draw_rect(grid, 18, 47, 21, 50, C['BEACON_B'])
    grid[17, 45:49] = C['BEACON_Y']

    # Silver Extension Ladder mounted on roof brackets (r=18..26, c=8..36)
    draw_rect(grid, 20, 8, 21, 36, C['LADDER_W'])
    draw_rect(grid, 25, 8, 26, 36, C['LADDER_W'])
    for c in range(10, 36, 4):
        draw_rect(grid, 20, c, 26, c + 1, C['SILVER'])

    # Chrome bumper and front grill (r=42..48, c=56..58)
    draw_rect(grid, 42, 56, 48, 58, C['SILVER'])

    # Wheels (centers at (50, 16) and (50, 46), rad=7)
    draw_ellipse(grid, 50, 16, 7, 7, C['TIRE_BLK'])
    draw_ellipse(grid, 50, 16, 3, 3, C['SILVER'])
    draw_ellipse(grid, 50, 46, 7, 7, C['TIRE_BLK'])
    draw_ellipse(grid, 50, 46, 3, 3, C['SILVER'])

    apply_outline(grid, C['OUT'])
    return grid

# 8. SPACE ROCKET (prod_vehicles_0008)
def draw_space_rocket() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#020617"),
        'SKY_NAVY': hex_to_rgba("#0F172A"),
        'STAR_W':   hex_to_rgba("#FFFFFF"),
        'STAR_Y':   hex_to_rgba("#FDE047"),
        'BODY_W':   hex_to_rgba("#F8FAFC"),
        'BODY_S':   hex_to_rgba("#CBD5E1"),
        'BODY_D':   hex_to_rgba("#64748B"),
        'RED_NOSE': hex_to_rgba("#EF4444"),
        'RED_FIN':  hex_to_rgba("#DC2626"),
        'PORT_CY':  hex_to_rgba("#38BDF8"),
        'PORT_BLU': hex_to_rgba("#0284C7"),
        'FLAME_W':  hex_to_rgba("#FEF08A"),
        'FLAME_OR': hex_to_rgba("#F97316"),
        'FLAME_RD': hex_to_rgba("#DC2626")
    }
    # Deep Space Cosmos background (r=0..64)
    for r in range(64):
        grid[r, :] = C['SKY_NAVY']

    # Distant Stars
    for sr, sc in [(8, 12), (14, 52), (6, 38), (28, 10), (48, 54), (58, 44), (22, 58)]:
        grid[sr, sc] = C['STAR_W']
        if (sr + sc) % 2 == 0: grid[sr, sc] = C['STAR_Y']

    # Retro Cylindrical Rocket Fuselage angled from (44, 20) to (18, 44)
    # Fuselage center line: dr = -1, dc = 1
    for step in range(30):
        cr = int(42 - step * 0.9)
        cc = int(22 + step * 0.9)
        draw_rect(grid, cr - 4, cc - 4, cr + 4, cc + 4, C['BODY_W'])
        grid[cr + 2:cr + 5, cc - 4:cc + 5] = C['BODY_S']
        grid[cr - 4:cr - 1, cc - 4:cc + 5] = C['BODY_D']

    # Sleek Red Nose Cone at top-right (r=10..18, c=44..54)
    for r in range(10, 19):
        w = int((r - 10) * 1.0)
        draw_rect(grid, r, 52 - w, r, 52 + w, C['RED_NOSE'])

    # Circular Porthole Window in mid-fuselage (r=22..28, c=32..38)
    draw_ellipse(grid, 25, 35, 4, 4, C['BODY_D'])
    draw_ellipse(grid, 25, 35, 3, 3, C['PORT_CY'])
    grid[24, 34] = C['STAR_W']

    # Red Aerodynamic Fins (Left wing r=36..48, c=12..22; Right wing r=26..38, c=38..48)
    draw_ellipse(grid, 42, 18, 6, 4, C['RED_FIN'])
    draw_ellipse(grid, 28, 42, 4, 6, C['RED_FIN'])

    # Exhaust Rocket Flame Plume trailing bottom-left (r=42..62, c=4..24)
    for r in range(44, 62):
        hw = int(6 - (r - 44) * 0.25)
        c_fl = int(18 - (r - 44) * 0.6)
        draw_rect(grid, r, c_fl - hw, r, c_fl + hw, C['FLAME_RD'])
        grid[r, c_fl - hw + 2:c_fl + hw - 1] = C['FLAME_OR']
        if r < 52: grid[r, c_fl - 1:c_fl + 2] = C['FLAME_W']

    apply_outline(grid, C['OUT'])
    return grid

# 9. HOT AIR BALLOON (prod_vehicles_0009)
def draw_hot_air_balloon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C1A30"),
        'SKY_T':    hex_to_rgba("#38BDF8"),
        'SKY_B':    hex_to_rgba("#BAE6FD"),
        'CLOUD':    hex_to_rgba("#FFFFFF"),
        'STR_CY':   hex_to_rgba("#06B6D4"),
        'STR_PK':   hex_to_rgba("#F43F5E"),
        'STR_YL':   hex_to_rgba("#FACC15"),
        'STR_PR':   hex_to_rgba("#8B5CF6"),
        'BASK_L':   hex_to_rgba("#D97706"),
        'BASK_D':   hex_to_rgba("#78350F"),
        'CABLE':    hex_to_rgba("#334155"),
        'FLAME':    hex_to_rgba("#F97316")
    }
    # Clear Azure Sky (r=0..46)
    for r in range(46):
        grid[r, :] = C['SKY_T'] if r < 24 else C['SKY_B']

    # Fluffy Clouds at bottom and sides
    draw_ellipse(grid, 54, 16, 8, 16, C['CLOUD'])
    draw_ellipse(grid, 56, 48, 8, 18, C['CLOUD'])
    draw_ellipse(grid, 52, 32, 6, 14, C['CLOUD'])

    # Balloon Envelope Teardrop Body (r=6..38, c=14..50)
    cr, cc = 20, 32
    # Sphere top (r=6..26)
    draw_ellipse(grid, cr, cc, 14, 17, C['STR_CY'])

    # Tapered cone lower skirt (r=26..38)
    for r in range(26, 38):
        t = (r - 26) / 12.0
        hw = int(16 - t * 10)
        draw_rect(grid, r, cc - hw, r, cc + hw, C['STR_CY'])

    # Distinct Vertical Color Gores / Stripes
    stripes = [
        (cc - 17, cc - 9, C['STR_PK']),
        (cc - 9, cc - 3, C['STR_YL']),
        (cc - 3, cc + 3, C['STR_CY']),
        (cc + 3, cc + 9, C['STR_PR']),
        (cc + 9, cc + 17, C['STR_PK'])
    ]
    for r in range(6, 38):
        for c1, c2, col in stripes:
            for c in range(c1, c2):
                if grid[r, c, 3] > 0:
                    grid[r, c] = col

    # Burner Flame glowing at envelope throat (r=38..41, c=30..34)
    draw_ellipse(grid, 39, 32, 2, 2, C['FLAME'])

    # Suspension Rigging Cables (r=40..46)
    for r in range(40, 46):
        grid[r, 26 + (r - 40)] = C['CABLE']
        grid[r, 38 - (r - 40)] = C['CABLE']

    # Square Wicker Basket (r=46..54, c=28..36)
    draw_rect(grid, 46, 28, 54, 36, C['BASK_L'])
    grid[51:55, 28:37] = C['BASK_D']
    grid[46:55, 35:37] = C['BASK_D']

    apply_outline(grid, C['OUT'])
    return grid

# 10. YELLOW SUBMARINE (prod_vehicles_0010)
def draw_yellow_submarine() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#0C243B"),
        'SEA_T':    hex_to_rgba("#0284C7"),
        'SEA_M':    hex_to_rgba("#0369A1"),
        'SEA_D':    hex_to_rgba("#075985"),
        'SUB_YEL':  hex_to_rgba("#FACC15"),
        'SUB_OR':   hex_to_rgba("#EAB308"),
        'SUB_D':    hex_to_rgba("#CA8A04"),
        'PORT_W':   hex_to_rgba("#FFFFFF"),
        'PORT_CY':  hex_to_rgba("#7DD3FC"),
        'PORT_D':   hex_to_rgba("#0284C7"),
        'PROP_BR':  hex_to_rgba("#D97706"),
        'BUBBLE':   hex_to_rgba("#E0F2FE"),
        'KELP':     hex_to_rgba("#15803D")
    }
    # Underwater Gradient (r=0..64)
    for r in range(64):
        grid[r, :] = C['SEA_T'] if r < 20 else (C['SEA_M'] if r < 44 else C['SEA_D'])

    # Deep Sea Kelp fronds at bottom right (r=42..64, c=48..60)
    for r in range(44, 64):
        grid[r, int(52 + np.sin(r * 0.4) * 3)] = C['KELP']
        grid[r, int(56 + np.sin(r * 0.4) * 3)] = C['KELP']

    # Submarine Oval Hull (center r=34, c=30, rad_r=12, rad_c=22)
    draw_ellipse(grid, 34, 30, 12, 22, C['SUB_YEL'])
    grid[38:46, 12:48] = C['SUB_OR']
    grid[42:46, 16:44] = C['SUB_D']

    # Conning Tower & Periscope on top (r=16..24, c=24..34)
    draw_rect(grid, 20, 26, 26, 34, C['SUB_YEL'])
    draw_rect(grid, 14, 28, 20, 30, C['SUB_OR'])
    draw_rect(grid, 14, 30, 16, 33, C['SUB_OR']) # periscope lens

    # Dual Circular Glass Portholes (centers at (32, 22) and (32, 34), rad=4)
    for pc in [22, 34]:
        draw_ellipse(grid, 32, pc, 5, 5, C['SUB_D'])
        draw_ellipse(grid, 32, pc, 4, 4, C['PORT_CY'])
        grid[30, pc - 1] = C['PORT_W']

    # Rear Propeller & Rudder (r=30..38, c=50..58)
    draw_rect(grid, 32, 50, 36, 54, C['SUB_OR'])
    draw_ellipse(grid, 34, 55, 6, 2, C['PROP_BR'])

    # Propeller Bubble Wake trailing behind to right (r=30..42, c=56..62)
    for br, bc in [(32, 58), (34, 60), (38, 59), (36, 62)]:
        draw_ellipse(grid, br, bc, 1, 1, C['BUBBLE'])

    apply_outline(grid, C['OUT'])
    return grid

VEHICLES_ARTWORKS = [
    ("prod_vehicles_0001", "Retro Camper Van", "vehicles", draw_camper_van),
    ("prod_vehicles_0002", "Classic Vespa",    "vehicles", draw_classic_vespa),
    ("prod_vehicles_0003", "Steam Locomotive", "vehicles", draw_steam_locomotive),
    ("prod_vehicles_0004", "Vintage Biplane",  "vehicles", draw_vintage_biplane),
    ("prod_vehicles_0005", "Sailboat",         "vehicles", draw_sailboat),
    ("prod_vehicles_0006", "Yellow School Bus", "vehicles", draw_school_bus),
    ("prod_vehicles_0007", "Red Fire Engine",   "vehicles", draw_fire_engine),
    ("prod_vehicles_0008", "Space Rocket",      "vehicles", draw_space_rocket),
    ("prod_vehicles_0009", "Hot Air Balloon",   "vehicles", draw_hot_air_balloon),
    ("prod_vehicles_0010", "Yellow Submarine",  "vehicles", draw_yellow_submarine),
]
