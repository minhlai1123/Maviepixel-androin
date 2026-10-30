"""
MAVIE Pilot Production Artworks Generator.
Creates exactly 10 high-quality 64x64 pixel art master PNGs and sidecar .meta.json files:
- prod_animals_0001: Shiba Inu (animals)
- prod_animals_0002: Red Panda (animals)
- prod_nature_0001: Fuji Sunset (nature)
- prod_flowers_0001: Cherry Blossom (flowers)
- prod_vehicles_0001: Retro Camper Van (vehicles)
- prod_food_0001: Delicious Ramen (food)
- prod_buildings_0001: Cozy Lighthouse (buildings)
- prod_sports_0001: Retro Skateboard (sports)
- prod_fantasy_0001: Wizard Potion (fantasy)
- prod_cute_0001: Boba Milk Tea (cute)

All 10 are Original Works created for MAVIE under CC0 1.0 Universal.
"""

import os
import json
import numpy as np
from PIL import Image

def hex_to_rgba(hex_str: str, alpha: int = 255):
    h = hex_str.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)

TRANSPARENT = (0, 0, 0, 0)

def create_meta(title: str, category: str):
    return {
        "title": title,
        "category": category,
        "author": "MAVIE",
        "source": "Original Work",
        "source_url": "",
        "license": "CC0 1.0 Universal",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
        "attribution_required": False,
        "commercial_use_allowed": True,
        "status": "verified"
    }

# ==============================================================================
# 1. SHIBA INU (prod_animals_0001) - 64x64
# ==============================================================================
def draw_shiba_inu() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    
    C = {
        'OUT': hex_to_rgba("#2B1E16"),
        'WHT': hex_to_rgba("#FFFFFF"),
        'CRM': hex_to_rgba("#F6EDE0"),
        'SHD_W': hex_to_rgba("#D8C8B5"),
        'G_BRT': hex_to_rgba("#E89642"),
        'G_MID': hex_to_rgba("#C96F22"),
        'G_DRK': hex_to_rgba("#9C4810"),
        'G_DEP': hex_to_rgba("#6B2C0B"),
        'BLUSH': hex_to_rgba("#E86565"),
        'TONGUE': hex_to_rgba("#C23B3B"),
        'RED': hex_to_rgba("#D32F2F"),
        'RED_D': hex_to_rgba("#8B1A1A"),
        'GOLD': hex_to_rgba("#FFD700"),
        'GOLD_D': hex_to_rgba("#C99A00"),
    }
    
    # Fill soft circular backdrop or draw clean Shiba bust
    # Ears: left ear (12..28, 12..26), right ear (12..28, 38..52)
    # Head circle centered at (36, 32), r=22
    for r in range(64):
        for c in range(64):
            # Left ear triangle
            in_left_ear = (r >= 10 and r <= 28 and c >= 14 and c <= 27 and (28 - r) >= (c - 14) * 1.3 and (28 - r) >= (27 - c) * 0.9)
            # Right ear triangle
            in_right_ear = (r >= 10 and r <= 28 and c >= 37 and c <= 50 and (28 - r) >= (50 - c) * 1.3 and (28 - r) >= (c - 37) * 0.9)
            
            # Head oval
            dr = (r - 36) / 20.0
            dc = (c - 32) / 22.0
            in_head = (dr*dr + dc*dc <= 1.0)
            
            # Neck & Chest
            in_chest = (r >= 48 and r <= 60 and abs(c - 32) <= (r - 30))
            
            if in_left_ear or in_right_ear:
                grid[r, c] = C['G_MID']
            elif in_head or in_chest:
                grid[r, c] = C['G_MID']

    # Detail Ears
    for r in range(12, 27):
        for c in range(16, 25):
            if (26 - r) >= (c - 16) * 1.3 and (26 - r) >= (24 - c):
                grid[r, c] = C['CRM']
                if c == 20: grid[r, c] = C['SHD_W']
    for r in range(12, 27):
        for c in range(39, 48):
            if (26 - r) >= (48 - c) * 1.3 and (26 - r) >= (c - 39):
                grid[r, c] = C['CRM']
                if c == 43: grid[r, c] = C['SHD_W']
                
    # Fur shading on head
    for r in range(20, 48):
        for c in range(14, 51):
            if grid[r, c, 3] > 0 and grid[r, c, 0] == C['G_MID'][0]:
                if r < 28:
                    grid[r, c] = C['G_BRT']
                elif c < 18 or c > 46 or r > 44:
                    grid[r, c] = C['G_DRK']
                elif r > 40:
                    grid[r, c] = C['G_DEP']

    # White Cheek & Muzzle masks (Iconic Shiba "Urajiro")
    for r in range(32, 54):
        for c in range(16, 48):
            # Muzzle heart shape
            dr = (r - 42) / 9.0
            dc_l = (c - 26) / 9.0
            dc_r = (c - 38) / 9.0
            dc_m = (c - 32) / 6.0
            if (dr*dr + dc_l*dc_l <= 1.0) or (dr*dr + dc_r*dc_r <= 1.0) or (r >= 38 and r <= 52 and abs(c - 32) <= 10):
                grid[r, c] = C['CRM']
                if r >= 48 or (abs(c - 32) > 8 and r >= 42):
                    grid[r, c] = C['SHD_W']
                    
    # Eyebrow white dots ("Maro")
    for r in range(27, 30):
        for c in range(23, 27):
            grid[r, c] = C['CRM']
        for c in range(37, 41):
            grid[r, c] = C['CRM']

    # Eyes (r=32..35, c=21..26 and c=38..43)
    for r in range(32, 36):
        for c in range(22, 26):
            grid[r, c] = C['OUT']
        for c in range(38, 42):
            grid[r, c] = C['OUT']
    grid[32, 23] = C['WHT'] # Highlight
    grid[32, 39] = C['WHT']

    # Cute Cheek Blush
    for r in range(38, 41):
        for c in range(18, 22):
            grid[r, c] = C['BLUSH']
        for c in range(42, 46):
            grid[r, c] = C['BLUSH']

    # Nose & Mouth
    for r in range(38, 41):
        for c in range(30, 35):
            grid[r, c] = C['OUT']
    grid[38, 32] = C['SHD_W'] # nose specular
    
    # Mouth line & tongue
    for r in range(41, 45):
        grid[r, 32] = C['OUT']
    grid[44, 30] = C['OUT']
    grid[44, 31] = C['OUT']
    grid[44, 33] = C['OUT']
    grid[44, 34] = C['OUT']
    
    # Open happy tongue
    for r in range(45, 49):
        for c in range(30, 35):
            grid[r, c] = C['TONGUE']
    grid[48, 31] = C['OUT']
    grid[48, 32] = C['OUT']
    grid[48, 33] = C['OUT']

    # Red Collar (r=52..56, c=18..46)
    for r in range(53, 57):
        for c in range(19, 45):
            dr = (c - 32) / 14.0
            if r - (dr*dr*1.5) >= 53:
                grid[r, c] = C['RED'] if r == 54 else C['RED_D']
                
    # Gold Bell at center (r=56..61, c=30..34)
    for r in range(56, 61):
        for c in range(30, 35):
            if (r - 58)**2 + (c - 32)**2 <= 5:
                grid[r, c] = C['GOLD'] if r <= 58 else C['GOLD_D']
    grid[59, 32] = C['OUT']

    # Clean Dark Outlines for character definition
    outline_mask = np.zeros((64, 64), dtype=bool)
    for r in range(64):
        for c in range(64):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= 64 or nc < 0 or nc >= 64 or grid[nr, nc, 3] == 0:
                        outline_mask[r, c] = True
                        break
    grid[outline_mask] = C['OUT']
    return grid

# ==============================================================================
# 2. RED PANDA (prod_animals_0002) - 64x64
# ==============================================================================
def draw_red_panda() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT': hex_to_rgba("#1C1514"),
        'WHT': hex_to_rgba("#FFFFFF"),
        'CRM': hex_to_rgba("#E8DEC8"),
        'RED_L': hex_to_rgba("#D85A2A"),
        'RED_M': hex_to_rgba("#B33E18"),
        'RED_D': hex_to_rgba("#7A220C"),
        'CHAR': hex_to_rgba("#332B2B"),
        'PINK': hex_to_rgba("#EAA0A0"),
        'BAM_L': hex_to_rgba("#68BB59"),
        'BAM_M': hex_to_rgba("#3B8E2D"),
        'BAM_D': hex_to_rgba("#1E5616"),
        'BRN_L': hex_to_rgba("#8D6E63"),
        'BRN_D': hex_to_rgba("#4E342E"),
        'EYE_H': hex_to_rgba("#FFF59D")
    }

    # Head base centered at (30, 32), r=18
    for r in range(64):
        for c in range(64):
            # Large round ears: left (10..22, 14..28), right (10..22, 36..50)
            in_l_ear = ((r - 18)**2 + (c - 20)**2 <= 55) and r < 24
            in_r_ear = ((r - 18)**2 + (c - 44)**2 <= 55) and r < 24
            # Head
            dr = (r - 30) / 16.0
            dc = (c - 32) / 20.0
            in_head = (dr*dr + dc*dc <= 1.0)
            
            if in_l_ear or in_r_ear:
                grid[r, c] = C['WHT']
            elif in_head:
                grid[r, c] = C['RED_M']

    # Ears interior: dark chestnut with white border
    for r in range(12, 22):
        for c in range(16, 24):
            if (r - 18)**2 + (c - 20)**2 <= 25:
                grid[r, c] = C['RED_D']
        for c in range(40, 48):
            if (r - 18)**2 + (c - 44)**2 <= 25:
                grid[r, c] = C['RED_D']

    # Forehead shading
    for r in range(16, 32):
        for c in range(22, 42):
            if grid[r, c, 3] > 0 and grid[r, c, 0] == C['RED_M'][0]:
                if r < 24:
                    grid[r, c] = C['RED_L']
                elif r > 28 and abs(c - 32) > 6:
                    grid[r, c] = C['RED_D']

    # White snout & tear stripes (iconic Red Panda face)
    for r in range(28, 44):
        for c in range(20, 44):
            # Muzzle center
            if r >= 34 and abs(c - 32) <= 7:
                grid[r, c] = C['WHT']
            # White eyebrow badges
            if r >= 26 and r <= 29 and (abs(c - 24) <= 2 or abs(c - 40) <= 2):
                grid[r, c] = C['WHT']
            # White cheek patches
            if r >= 32 and r <= 42 and (c <= 21 or c >= 43) and grid[r, c, 3] > 0:
                grid[r, c] = C['WHT']

    # Dark eye patches & tear streaks
    for r in range(30, 42):
        for c in range(23, 28):
            if r >= 32 and (r - 33)**2 + (c - 26)**2 <= 6 or (r > 35 and c == 26):
                grid[r, c] = C['RED_D']
        for c in range(36, 41):
            if r >= 32 and (r - 33)**2 + (c - 38)**2 <= 6 or (r > 35 and c == 38):
                grid[r, c] = C['RED_D']

    # Eyes (r=32..35, c=25..27 and c=37..39)
    for r in range(32, 35):
        grid[r, 25] = C['OUT']
        grid[r, 26] = C['OUT']
        grid[r, 37] = C['OUT']
        grid[r, 38] = C['OUT']
    grid[32, 25] = C['WHT']
    grid[32, 37] = C['WHT']

    # Nose & Mouth
    for r in range(35, 38):
        for c in range(31, 34):
            grid[r, c] = C['OUT']
    grid[35, 32] = C['PINK']
    grid[38, 32] = C['OUT']
    grid[39, 31] = C['OUT']
    grid[39, 33] = C['OUT']

    # Bamboo Branch in foreground (r=46..54, c=4..60)
    for r in range(48, 54):
        for c in range(4, 60):
            grid[r, c] = C['BAM_M']
            if r == 48: grid[r, c] = C['BAM_L']
            elif r == 53: grid[r, c] = C['BAM_D']
            # Nodes
            if c in [18, 36, 52]: grid[r, c] = C['BAM_D']
            
    # Bamboo leaves
    leaf_coords = [(44,14), (43,15), (42,16), (41,17), (40,18),
                   (45,38), (44,39), (43,40), (42,41), (41,42)]
    for r, c in leaf_coords:
        grid[r, c] = C['BAM_L']
        grid[r+1, c] = C['BAM_M']

    # Cute black paws clutching bamboo
    for r in range(44, 50):
        for c in range(20, 27):
            if (r - 47)**2 + (c - 23)**2 <= 8:
                grid[r, c] = C['CHAR']
        for c in range(37, 44):
            if (r - 47)**2 + (c - 41)**2 <= 8:
                grid[r, c] = C['CHAR']

    # Dark Outlines
    outline_mask = np.zeros((64, 64), dtype=bool)
    for r in range(64):
        for c in range(64):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= 64 or nc < 0 or nc >= 64 or grid[nr, nc, 3] == 0:
                        outline_mask[r, c] = True
                        break
    grid[outline_mask] = C['OUT']
    return grid

# ==============================================================================
# 3. FUJI SUNSET (prod_nature_0001) - 64x64
# ==============================================================================
def draw_fuji_sunset() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'SKY_NAVY': hex_to_rgba("#1C153B"),
        'SKY_VIO':  hex_to_rgba("#3C1E55"),
        'SKY_MAG':  hex_to_rgba("#6F235E"),
        'SKY_ROSE': hex_to_rgba("#AB325A"),
        'SKY_COR':  hex_to_rgba("#DB4B46"),
        'SKY_ORG':  hex_to_rgba("#F17B32"),
        'SKY_AMB':  hex_to_rgba("#FFAC38"),
        'SKY_GLD':  hex_to_rgba("#FFE26E"),
        'SUN_CORE': hex_to_rgba("#FFF5C0"),
        'SUN_GLOW': hex_to_rgba("#FF7043"),
        'SNOW_W':   hex_to_rgba("#FFFFFF"),
        'SNOW_S':   hex_to_rgba("#B9CEE6"),
        'MTN_UPP':  hex_to_rgba("#5F527E"),
        'MTN_MID':  hex_to_rgba("#3A3258"),
        'MTN_BASE': hex_to_rgba("#221D38"),
        'TREES':    hex_to_rgba("#0C091A")
    }

    # Sky Gradient (r=0..46)
    for r in range(64):
        for c in range(64):
            if r < 8:    grid[r, c] = C['SKY_NAVY']
            elif r < 14: grid[r, c] = C['SKY_VIO']
            elif r < 20: grid[r, c] = C['SKY_MAG']
            elif r < 26: grid[r, c] = C['SKY_ROSE']
            elif r < 32: grid[r, c] = C['SKY_COR']
            elif r < 38: grid[r, c] = C['SKY_ORG']
            elif r < 44: grid[r, c] = C['SKY_AMB']
            else:        grid[r, c] = C['SKY_GLD']

    # Big Sunset Sun disk behind Fuji (centered at r=34, c=32, radius=13)
    for r in range(64):
        for c in range(64):
            dist2 = (r - 34)**2 + (c - 32)**2
            if dist2 <= 169:
                grid[r, c] = C['SUN_CORE'] if dist2 <= 64 else C['SUN_GLOW']

    # Mount Fuji Cone
    # Summit from r=24 (width=14, c=25..39), sloping down to base r=56 (c=6..58)
    for r in range(24, 58):
        # Trapezoidal width expansion
        hw = 7 + int((r - 24) * 0.65)
        for c in range(32 - hw, 32 + hw + 1):
            if c < 0 or c >= 64: continue
            # Snow cap r=24..34 with jagged fingers
            is_snow = False
            if r <= 29:
                is_snow = True
            elif r <= 35:
                # Jagged tongues of snow
                finger_offset = (c % 4 == 0 or c % 5 == 0) and r <= 33
                deep_crevice = (c in [28, 32, 36]) and r <= 35
                is_snow = finger_offset or deep_crevice

            if is_snow:
                grid[r, c] = C['SNOW_W'] if c <= 32 else C['SNOW_S']
            else:
                if r < 38:   grid[r, c] = C['MTN_UPP']
                elif r < 48: grid[r, c] = C['MTN_MID']
                else:        grid[r, c] = C['MTN_BASE']

    # Lake Reflection / Base foothills (r=56..63)
    for r in range(56, 64):
        for c in range(64):
            if r < 59:
                grid[r, c] = C['SKY_MAG'] if (r + c) % 2 == 0 else C['SKY_ORG']
            else:
                grid[r, c] = C['TREES']

    # Silhouette Pine Trees in foreground (left & right)
    for c in range(0, 16):
        h = 18 - c
        for r in range(64 - h, 64):
            grid[r, c] = C['TREES']
    for c in range(48, 64):
        h = 2 + (c - 48)
        for r in range(64 - h, 64):
            grid[r, c] = C['TREES']

    # Iconic Pagoda silhouette roof peak on left (r=44..52, c=10..18)
    for r in range(46, 54):
        w = (r - 46) * 2
        for c in range(14 - w//2, 14 + w//2 + 1):
            if 0 <= c < 64:
                grid[r, c] = C['TREES']

    return grid

# ==============================================================================
# 4. CHERRY BLOSSOM (prod_flowers_0001) - 64x64
# ==============================================================================
def draw_cherry_blossom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':    hex_to_rgba("#2C1820"),
        'WHT':    hex_to_rgba("#FFFFFF"),
        'ROSE_P': hex_to_rgba("#FFE2EC"),
        'ROSE_M': hex_to_rgba("#FFB0C7"),
        'ROSE_D': hex_to_rgba("#EA5989"),
        'STAMEN': hex_to_rgba("#C2185B"),
        'POLLEN': hex_to_rgba("#FFCA28"),
        'BARK_L': hex_to_rgba("#8D6E63"),
        'BARK_M': hex_to_rgba("#5D4037"),
        'BARK_D': hex_to_rgba("#3E2723"),
        'LEAF_L': hex_to_rgba("#81C784"),
        'LEAF_D': hex_to_rgba("#388E3C"),
        'BUD_BL': hex_to_rgba("#F48FB1")
    }

    # Wooden Branch winding diagonally from top-left (0, 0) to bottom-right (48, 63)
    branch_points = [
        (8, 0), (12, 10), (18, 20), (25, 32), (32, 44), (40, 54), (46, 63)
    ]
    for i in range(len(branch_points) - 1):
        r1, c1 = branch_points[i]
        r2, c2 = branch_points[i+1]
        steps = max(abs(r2 - r1), abs(c2 - c1)) * 2
        for s in range(steps + 1):
            t = s / steps
            r = int(r1 + t * (r2 - r1))
            c = int(c1 + t * (c2 - c1))
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    if dr*dr + dc*dc <= 4 and 0 <= r+dr < 64 and 0 <= c+dc < 64:
                        grid[r+dr, c+dc] = C['BARK_M']
                        if dr < 0: grid[r+dr, c+dc] = C['BARK_L']
                        elif dr > 0: grid[r+dr, c+dc] = C['BARK_D']

    # Small twigs
    for r, c in [(20, 24), (21, 25), (22, 26), (23, 27), (24, 28)]:
        grid[r, c] = C['BARK_L']
    for r, c in [(36, 48), (35, 49), (34, 50), (33, 51)]:
        grid[r, c] = C['BARK_L']

    # Helper to draw a 5-petal sakura flower
    def draw_sakura(center_r, center_c, size):
        for angle_deg in range(0, 360, 72):
            rad = np.radians(angle_deg - 18)
            # Petal center
            pr = center_r + int(np.sin(rad) * size * 0.75)
            pc = center_c + int(np.cos(rad) * size * 0.75)
            # Oval petal
            for dr in range(-size, size + 1):
                for dc in range(-size, size + 1):
                    if dr*dr + dc*dc <= (size*0.7)**2:
                        rr, cc = pr + dr, pc + dc
                        if 0 <= rr < 64 and 0 <= cc < 64:
                            dist = np.sqrt(dr*dr + dc*dc)
                            if dist <= size * 0.3:
                                grid[rr, cc] = C['ROSE_P']
                            elif dist <= size * 0.5:
                                grid[rr, cc] = C['ROSE_M']
                            else:
                                grid[rr, cc] = C['ROSE_D']
        # Flower center
        for dr in range(-3, 4):
            for dc in range(-3, 4):
                if dr*dr + dc*dc <= 9:
                    grid[center_r + dr, center_c + dc] = C['STAMEN']
        # Golden stamens & pistils
        for angle_deg in range(0, 360, 45):
            rad = np.radians(angle_deg)
            sr = center_r + int(np.sin(rad) * 3)
            sc = center_c + int(np.cos(rad) * 3)
            if 0 <= sr < 64 and 0 <= sc < 64:
                grid[sr, sc] = C['POLLEN']
        grid[center_r, center_c] = C['WHT']

    # 3 Beautiful Sakura Flowers
    draw_sakura(22, 18, 9)  # Top-left blossom
    draw_sakura(34, 38, 11) # Central large blossom
    draw_sakura(48, 22, 8)  # Lower blossom

    # Buds
    for br, bc in [(14, 38), (15, 39), (42, 54), (43, 55)]:
        for dr in range(-2, 3):
            for dc in range(-2, 3):
                if dr*dr + dc*dc <= 4:
                    grid[br+dr, bc+dc] = C['BUD_BL']
        grid[br-1, bc] = C['LEAF_L']
        grid[br, bc-1] = C['LEAF_D']

    # Floating Petals drifting in breeze
    floating = [(10, 48), (18, 56), (30, 58), (56, 42), (58, 12), (52, 5)]
    for fr, fc in floating:
        for dr, dc in [(0,0), (0,1), (1,0), (1,1), (-1,0)]:
            grid[fr+dr, fc+dc] = C['ROSE_M']
        grid[fr, fc] = C['WHT']

    # Crisp Dark Outline
    outline_mask = np.zeros((64, 64), dtype=bool)
    for r in range(64):
        for c in range(64):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= 64 or nc < 0 or nc >= 64 or grid[nr, nc, 3] == 0:
                        outline_mask[r, c] = True
                        break
    grid[outline_mask] = C['OUT']
    return grid

# ==============================================================================
# 5. RETRO CAMPER VAN (prod_vehicles_0001) - 64x64
# ==============================================================================
def draw_camper_van() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#14181E"),
        'WHT':     hex_to_rgba("#FFFFFF"),
        'CRM':     hex_to_rgba("#F2EEE6"),
        'CRM_SHD': hex_to_rgba("#D2CCC2"),
        'TEAL_L':  hex_to_rgba("#2DD4BF"),
        'TEAL_M':  hex_to_rgba("#0D9488"),
        'TEAL_D':  hex_to_rgba("#115E59"),
        'CHROME':  hex_to_rgba("#E2E8F0"),
        'CHROME_D':hex_to_rgba("#94A3B8"),
        'GLASS_L': hex_to_rgba("#7DD3FC"),
        'GLASS_D': hex_to_rgba("#0284C7"),
        'HEADLGT': hex_to_rgba("#FDE047"),
        'AMBER':   hex_to_rgba("#F97316"),
        'SURF_COR':hex_to_rgba("#FB7185"),
        'TIRE_BLK':hex_to_rgba("#1E293B")
    }

    # Surfboard on roof rack (r=12..16, c=14..54)
    for r in range(12, 16):
        for c in range(14, 52):
            if (c - 33)**2 / 380.0 + (r - 14)**2 / 4.0 <= 1.0:
                grid[r, c] = C['SURF_COR']
                if r == 13: grid[r, c] = C['WHT']
    # Roof rack bars (r=16..19, c=18..48)
    for c in [22, 33, 44]:
        for r in range(16, 20):
            grid[r, c] = C['CHROME']

    # Camper Body Outline box:
    # Roof (curved): r=18..22, c=10..52
    # Upper Cabin (Cream): r=22..34, c=8..55
    # Lower Body (Teal): r=34..50, c=8..56
    for r in range(19, 51):
        for c in range(8, 56):
            # Curved front (c=8..14) and rear (c=50..55)
            if c < 12 and r < 25 and (12 - c) + (25 - r) > 7: continue
            if c > 52 and r < 25 and (c - 52) + (25 - r) > 6: continue
            
            if r <= 22:
                grid[r, c] = C['WHT']
            elif r <= 34:
                grid[r, c] = C['CRM']
            elif r <= 42:
                grid[r, c] = C['TEAL_L']
            else:
                grid[r, c] = C['TEAL_M']

    # Windows (Split front windshield and side windows)
    # Windshield front: r=24..32, c=11..18
    for r in range(24, 32):
        for c in range(11, 18):
            grid[r, c] = C['GLASS_D'] if (r + c) % 3 == 0 else C['GLASS_L']
    # Side windows: c=22..33 and c=37..49
    for r in range(24, 32):
        for c in range(21, 33):
            grid[r, c] = C['GLASS_D'] if (r + c) % 3 == 0 else C['GLASS_L']
        for c in range(36, 48):
            grid[r, c] = C['GLASS_D'] if (r + c) % 3 == 0 else C['GLASS_L']

    # V-line characteristic on front (c=8..18, r=34..42)
    for c in range(8, 16):
        vr = 34 + (c - 8)
        if vr < 50:
            grid[vr, c] = C['CRM']
            grid[vr+1, c] = C['CRM']

    # Front Headlight (r=38..42, c=8..11)
    for r in range(38, 42):
        for c in range(8, 12):
            grid[r, c] = C['HEADLGT']
    grid[39, 9] = C['WHT']
    # Amber indicator (r=43..44, c=9..10)
    grid[43, 9] = C['AMBER']
    grid[43, 10] = C['AMBER']

    # Wheel Wells (cutouts at front c=16..26, rear c=42..52, r=46..54)
    wheels = [(49, 21), (49, 47)]
    for wr, wc in wheels:
        for r in range(wr - 6, wr + 7):
            for c in range(wc - 6, wc + 7):
                dist2 = (r - wr)**2 + (c - wc)**2
                if dist2 <= 36:
                    grid[r, c] = C['TIRE_BLK']
                if dist2 <= 16:
                    grid[r, c] = C['CHROME']
                if dist2 <= 4:
                    grid[r, c] = C['CHROME_D']

    # Chrome Bumpers (front r=46..48, c=6..10; rear r=46..48, c=54..58)
    for r in range(46, 49):
        for c in range(6, 10):
            grid[r, c] = C['CHROME']
        for c in range(54, 58):
            grid[r, c] = C['CHROME']

    # Chrome side stripe
    for c in range(12, 54):
        grid[34, c] = C['CHROME']

    # Dark Outline
    outline_mask = np.zeros((64, 64), dtype=bool)
    for r in range(64):
        for c in range(64):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= 64 or nc < 0 or nc >= 64 or grid[nr, nc, 3] == 0:
                        outline_mask[r, c] = True
                        break
    grid[outline_mask] = C['OUT']
    return grid

# ==============================================================================
# 6. DELICIOUS RAMEN (prod_food_0001) - 64x64
# ==============================================================================
def draw_delicious_ramen() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#181418"),
        'BOWL_BL': hex_to_rgba("#1E40AF"),
        'BOWL_DK': hex_to_rgba("#172554"),
        'BOWL_W':  hex_to_rgba("#F8FAFC"),
        'BOWL_S':  hex_to_rgba("#CBD5E1"),
        'BROTH_L': hex_to_rgba("#D97706"),
        'BROTH_D': hex_to_rgba("#92400E"),
        'NOODLE':  hex_to_rgba("#FDE047"),
        'NOODLE_S':hex_to_rgba("#CA8A04"),
        'EGG_WHT': hex_to_rgba("#FFFFFF"),
        'EGG_YLK': hex_to_rgba("#EA580C"),
        'PORK_M':  hex_to_rgba("#C2410C"),
        'PORK_F':  hex_to_rgba("#FDBA74"),
        'SCALL':   hex_to_rgba("#22C55E"),
        'NARUTO_P':hex_to_rgba("#F43F5E")
    }

    # Bowl center at (36, 32), top opening ellipse: r_rad=12, c_rad=24
    # Bowl body extends to r=54
    for r in range(24, 56):
        for c in range(8, 56):
            # Outer bowl curve
            dr = (r - 36) / 18.0
            dc = (c - 32) / 24.0
            if r >= 36 and dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['BOWL_BL']
                if dr > 0.6 or dc > 0.6: grid[r, c] = C['BOWL_DK']
            elif r < 36 and ((r - 36)/10.0)**2 + dc*dc <= 1.0:
                grid[r, c] = C['BOWL_BL']

    # Bowl Base Stand (r=53..56, c=22..42)
    for r in range(53, 57):
        for c in range(22, 42):
            grid[r, c] = C['BOWL_DK']

    # Soup Surface Ellipse inside rim (centered at r=34, c=32, r_rad=9, c_rad=22)
    for r in range(26, 44):
        for c in range(11, 53):
            dr = (r - 34) / 8.5
            dc = (c - 32) / 21.0
            if dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['BROTH_L']
                if dr > 0.3: grid[r, c] = C['BROTH_D']

    # Nori Seaweed Sheet standing in bowl (left rear: r=18..34, c=13..21)
    for r in range(18, 34):
        for c in range(13, 22):
            grid[r, c] = C['OUT']
            if c == 17 or r == 22: grid[r, c] = C['BOWL_DK']

    # Wavy Noodles texture
    for r in range(30, 42):
        for c in range(20, 48):
            if grid[r, c, 3] > 0 and grid[r, c, 0] in [C['BROTH_L'][0], C['BROTH_D'][0]]:
                if (r + (c // 2)) % 3 == 0:
                    grid[r, c] = C['NOODLE']
                elif (r + (c // 2)) % 3 == 1:
                    grid[r, c] = C['NOODLE_S']

    # Chashu Pork Slice (r=28..38, c=34..46)
    for r in range(28, 38):
        for c in range(34, 46):
            dr = (r - 33) / 4.5
            dc = (c - 40) / 5.5
            if dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['PORK_F'] if dr*dr + dc*dc <= 0.4 else C['PORK_M']

    # Ajitsuke Tamago (Half Boiled Egg) at (36, 26)
    for r in range(32, 41):
        for c in range(21, 31):
            dr = (r - 36) / 4.0
            dc = (c - 26) / 4.5
            if dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['EGG_WHT']
                if dr*dr + dc*dc <= 0.4:
                    grid[r, c] = C['EGG_YLK']

    # Narutomaki (Fish Cake with Pink Spiral) at (30, 28)
    for r in range(27, 34):
        for c in range(25, 33):
            dr = (r - 30) / 3.0
            dc = (c - 29) / 3.5
            if dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['BOWL_W']
                if abs(dr*dr + dc*dc - 0.4) <= 0.2:
                    grid[r, c] = C['NARUTO_P']

    # Chopped Spring Onions (emerald sprinkles)
    scallion_locs = [(38, 31), (39, 32), (37, 33), (40, 34), (39, 36), (38, 38), (41, 37)]
    for r, c in scallion_locs:
        grid[r, c] = C['SCALL']
        grid[r, c+1] = C['SCALL']

    # Steam rising from bowl (r=10..24, c=24..44)
    steam = [(14, 28), (15, 29), (16, 29), (18, 28), (20, 27),
             (12, 36), (14, 37), (16, 37), (18, 38), (20, 39)]
    for r, c in steam:
        grid[r, c] = C['BOWL_S']

    # Ceramic decorative rim line (white geometric band)
    for c in range(9, 55):
        if grid[35, c, 3] > 0 and grid[35, c, 0] == C['BOWL_BL'][0]:
            if c % 3 == 0: grid[35, c] = C['BOWL_W']

    # Dark Outlines
    outline_mask = np.zeros((64, 64), dtype=bool)
    for r in range(64):
        for c in range(64):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= 64 or nc < 0 or nc >= 64 or grid[nr, nc, 3] == 0:
                        outline_mask[r, c] = True
                        break
    grid[outline_mask] = C['OUT']
    return grid

# ==============================================================================
# 7. COZY LIGHTHOUSE (prod_buildings_0001) - 64x64
# ==============================================================================
def draw_cozy_lighthouse() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':     hex_to_rgba("#0F172A"),
        'SKY_DK':  hex_to_rgba("#1E1B4B"),
        'SKY_MID': hex_to_rgba("#312E81"),
        'SEA_DK':  hex_to_rgba("#0C4A6E"),
        'SEA_LGT': hex_to_rgba("#0284C7"),
        'WHITE':   hex_to_rgba("#F8FAFC"),
        'WHITE_S': hex_to_rgba("#94A3B8"),
        'RED':     hex_to_rgba("#DC2626"),
        'RED_S':   hex_to_rgba("#991B1B"),
        'GOLD_BRT':hex_to_rgba("#FEF08A"),
        'BEAM':    hex_to_rgba("#FDE047"),
        'BEAM_SFT':hex_to_rgba("#CA8A04"),
        'ROCK_L':  hex_to_rgba("#64748B"),
        'ROCK_D':  hex_to_rgba("#334155"),
        'GRASS':   hex_to_rgba("#4D7C0F")
    }

    # Night Sky (r=0..46)
    for r in range(46):
        for c in range(64):
            grid[r, c] = C['SKY_DK'] if r < 24 else C['SKY_MID']

    # Ocean (r=46..64)
    for r in range(46, 64):
        for c in range(64):
            grid[r, c] = C['SEA_DK'] if (r + c) % 4 != 0 else C['SEA_LGT']

    # Light Beam sweeping across left night sky
    for r in range(6, 26):
        for c in range(0, 30):
            # Cone from lantern at (14, 30) expanding left
            dc = 30 - c
            dr = abs(r - (14 - dc * 0.15))
            if dr <= dc * 0.45:
                grid[r, c] = C['BEAM'] if dr <= dc * 0.2 else C['BEAM_SFT']

    # Rocky Cliff Base (r=44..64, c=16..64)
    for r in range(44, 64):
        for c in range(18, 64):
            if r >= 48 or (c >= 24 and r >= 45):
                grid[r, c] = C['ROCK_D']
                if (r + c) % 3 == 0: grid[r, c] = C['ROCK_L']
    # Grassy cliff top
    for c in range(20, 60):
        grid[46, c] = C['GRASS']
        grid[47, c] = C['GRASS']

    # Lighthouse Tower (c=27..35, tapering from r=16 to r=48)
    for r in range(16, 48):
        hw = 3 + int((r - 16) * 0.08)
        for c in range(31 - hw, 31 + hw + 1):
            # Red & White stripes (each ~8px tall)
            is_red = (r >= 22 and r < 30) or (r >= 38 and r < 46)
            if is_red:
                grid[r, c] = C['RED'] if c <= 31 else C['RED_S']
            else:
                grid[r, c] = C['WHITE'] if c <= 31 else C['WHITE_S']

    # Lantern Room (r=10..16, c=28..34)
    for r in range(11, 16):
        for c in range(28, 34):
            grid[r, c] = C['GOLD_BRT']
    grid[10, 29] = C['OUT']
    grid[10, 30] = C['OUT']
    grid[10, 31] = C['OUT']
    grid[10, 32] = C['OUT']
    grid[9, 30] = C['OUT']
    grid[9, 31] = C['OUT']
    # Railing
    for c in range(27, 35):
        grid[16, c] = C['OUT']

    # Keeper's Cottage next to tower (r=38..46, c=38..52)
    for r in range(40, 47):
        for c in range(38, 52):
            grid[r, c] = C['WHITE']
    # Roof (red pitched)
    for r in range(36, 40):
        w = (r - 36) * 2
        for c in range(45 - w - 2, 45 + w + 2):
            if 36 <= c < 54:
                grid[r, c] = C['RED']
    # Warm glowing window
    for r in range(42, 45):
        for c in range(42, 46):
            grid[r, c] = C['GOLD_BRT']

    # Stars in night sky
    stars = [(4, 8), (8, 18), (5, 42), (8, 52), (12, 60), (3, 58)]
    for r, c in stars:
        grid[r, c] = C['WHITE']

    return grid

# ==============================================================================
# 8. RETRO SKATEBOARD (prod_sports_0001) - 64x64
# ==============================================================================
def draw_retro_skateboard() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':      hex_to_rgba("#111827"),
        'GRIP':     hex_to_rgba("#1F2937"),
        'GRIP_L':   hex_to_rgba("#374151"),
        'CYAN':     hex_to_rgba("#06B6D4"),
        'BLUE':     hex_to_rgba("#0284C7"),
        'MAGENTA':  hex_to_rgba("#EC4899"),
        'PURPLE':   hex_to_rgba("#9333EA"),
        'YELLOW':   hex_to_rgba("#FACC15"),
        'ORANGE':   hex_to_rgba("#F97316"),
        'LIME':     hex_to_rgba("#84CC16"),
        'LIME_D':   hex_to_rgba("#4D7C0F"),
        'SILVER':   hex_to_rgba("#E2E8F0"),
        'SILVER_D': hex_to_rgba("#64748B"),
        'WOOD_PLY': hex_to_rgba("#78350F")
    }

    # Dynamic angled skateboard deck from bottom-left (50, 10) to top-right (14, 54)
    # Length ~50px, width ~12px rotated at ~-40 degrees
    center_r, center_c = 32, 32
    cos_a = np.cos(np.radians(-40))
    sin_a = np.sin(np.radians(-40))

    for r in range(64):
        for c in range(64):
            # Local coordinates along deck length (u) and width (v)
            dr = r - center_r
            dc = c - center_c
            u = dc * cos_a + dr * sin_a
            v = -dc * sin_a + dr * cos_a

            if abs(u) <= 24 and abs(v) <= 6:
                # Rounded kicktails
                if abs(u) > 20 and (abs(u) - 20)**2 + v**2 > 36:
                    continue
                
                # Bottom graphics: bold vaporwave chevron / flame bars
                if u < -10:
                    grid[r, c] = C['CYAN'] if v <= 0 else C['BLUE']
                elif u < 0:
                    grid[r, c] = C['MAGENTA'] if v <= 0 else C['PURPLE']
                elif u < 10:
                    grid[r, c] = C['ORANGE'] if v <= 0 else C['YELLOW']
                else:
                    grid[r, c] = C['CYAN'] if v <= 0 else C['BLUE']

                # Wood ply edge border
                if abs(v) == 6 or abs(u) == 23:
                    grid[r, c] = C['WOOD_PLY']

    # Metallic Trucks & 4 Neon Lime Polyurethane Wheels
    # Front truck at u=14, rear truck at u=-14
    for u_pos in [-14, 14]:
        for v_pos in [-8, 8]:
            # Rotate back to screen coordinates
            wr = int(center_r + u_pos * sin_a + v_pos * cos_a)
            wc = int(center_c + u_pos * cos_a - v_pos * sin_a)
            # Wheel circle r=3
            for dr in range(-3, 4):
                for dc in range(-3, 4):
                    if dr*dr + dc*dc <= 9 and 0 <= wr+dr < 64 and 0 <= wc+dc < 64:
                        grid[wr+dr, wc+dc] = C['LIME'] if dr <= 0 else C['LIME_D']
                        if dr == 0 and dc == 0: grid[wr+dr, wc+dc] = C['SILVER']

        # Truck metal hanger bar
        tr1_r = int(center_r + u_pos * sin_a - 6 * cos_a)
        tr1_c = int(center_c + u_pos * cos_a + 6 * sin_a)
        tr2_r = int(center_r + u_pos * sin_a + 6 * cos_a)
        tr2_c = int(center_c + u_pos * cos_a - 6 * sin_a)
        steps = 12
        for s in range(steps + 1):
            t = s / steps
            tr = int(tr1_r + t * (tr2_r - tr1_r))
            tc = int(tr1_c + t * (tr2_c - tr1_c))
            if 0 <= tr < 64 and 0 <= tc < 64:
                grid[tr, tc] = C['SILVER']
                if 0 <= tr+1 < 64: grid[tr+1, tc] = C['SILVER_D']

    # Speed motion accents / stars
    sparks = [(12, 42), (10, 45), (14, 48), (48, 16), (50, 20), (52, 14)]
    for r, c in sparks:
        grid[r, c] = C['YELLOW']

    # Dark Outlines
    outline_mask = np.zeros((64, 64), dtype=bool)
    for r in range(64):
        for c in range(64):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= 64 or nc < 0 or nc >= 64 or grid[nr, nc, 3] == 0:
                        outline_mask[r, c] = True
                        break
    grid[outline_mask] = C['OUT']
    return grid

# ==============================================================================
# 9. WIZARD POTION (prod_fantasy_0001) - 64x64
# ==============================================================================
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
        'GLASS_BL':hex_to_rgba("#06B6D4"),
        'GOLD_BRT':hex_to_rgba("#FDE047"),
        'GOLD_MID':hex_to_rgba("#D97706"),
        'GOLD_DRK':hex_to_rgba("#78350F"),
        'CORK_L':  hex_to_rgba("#D4A373"),
        'CORK_D':  hex_to_rgba("#8C5835"),
        'WAX_RED': hex_to_rgba("#E11D48")
    }

    # Spherical flask centered at (38, 32), radius=16
    # Flask neck: r=14..24, c=28..36
    center_r, center_c = 38, 32
    for r in range(64):
        for c in range(64):
            dr = r - center_r
            dc = c - center_c
            # Sphere
            in_sphere = (dr*dr + dc*dc <= 256)
            # Neck
            in_neck = (r >= 14 and r <= 24 and abs(c - center_c) <= 4)
            # Rim lip
            in_rim = (r >= 12 and r <= 14 and abs(c - center_c) <= 6)

            if in_sphere or in_neck or in_rim:
                # Glass body base
                grid[r, c] = C['VIO_DRK']

    # Wooden Cork Stopper in neck (r=6..13, c=29..35)
    for r in range(6, 13):
        for c in range(29, 35):
            grid[r, c] = C['CORK_L'] if c <= 32 else C['CORK_D']
    # Dripping crimson wax seal
    for r in range(10, 15):
        grid[r, 34] = C['WAX_RED']
    grid[11, 35] = C['WAX_RED']

    # Glowing Magical Liquid inside sphere (fills from r=28 down to r=52)
    for r in range(28, 53):
        for c in range(17, 48):
            dr = r - center_r
            dc = c - center_c
            if dr*dr + dc*dc <= 220:
                # Liquid gradient with glowing core
                if r <= 31:
                    # Meniscus liquid surface
                    grid[r, c] = C['VIO_LGT']
                elif dr*dr + dc*dc <= 64:
                    grid[r, c] = C['VIO_BRT']
                elif r <= 42:
                    grid[r, c] = C['VIO_MID']
                else:
                    grid[r, c] = C['VIO_DRK']

    # Floating Stardust Bubbles in potion
    bubbles = [(34, 27), (38, 36), (42, 29), (45, 34), (40, 24)]
    for br, bc in bubbles:
        grid[br, bc] = C['GLASS_W']
        grid[br+1, bc] = C['VIO_LGT']

    # Curved Glass Specular Highlight (crescent shine on upper-left)
    for r in range(26, 44):
        for c in range(19, 25):
            dr = r - center_r
            dc = c - center_c
            if 180 <= dr*dr + dc*dc <= 240 and dc < 0 and dr < 4:
                grid[r, c] = C['GLASS_W']
    # Small secondary shine bottom right
    for r, c in [(48, 42), (49, 41), (50, 40)]:
        grid[r, c] = C['GLASS_CY']

    # Ornate Brass Base Mount & Stand (r=50..58, c=20..44)
    for r in range(50, 58):
        for c in range(20, 44):
            if r >= 54 or (abs(c - 32) >= 12 and (r - 50)**2 + (abs(c-32)-12)**2 <= 16):
                grid[r, c] = C['GOLD_MID']
                if r == 55: grid[r, c] = C['GOLD_BRT']
                elif r >= 57: grid[r, c] = C['GOLD_DRK']

    # Magical sparkles around potion
    sparkles = [(18, 18), (22, 14), (20, 48), (26, 52), (12, 44)]
    for sr, sc in sparkles:
        grid[sr, sc] = C['GLASS_W']
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            grid[sr+dr, sc+dc] = C['VIO_LGT']

    # Dark Outlines
    outline_mask = np.zeros((64, 64), dtype=bool)
    for r in range(64):
        for c in range(64):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= 64 or nc < 0 or nc >= 64 or grid[nr, nc, 3] == 0:
                        outline_mask[r, c] = True
                        break
    grid[outline_mask] = C['OUT']
    return grid

# ==============================================================================
# 10. BOBA MILK TEA (prod_cute_0001) - 64x64
# ==============================================================================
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

    # Angled Striped Straw protruding through lid (r=4..24, c=34..44)
    for r in range(4, 25):
        c_center = 42 - int((24 - r) * 0.4)
        for dc in [-2, -1, 0, 1]:
            c = c_center + dc
            if (r // 3) % 2 == 0:
                grid[r, c] = C['STRAW_P']
            else:
                grid[r, c] = C['STRAW_W']

    # Clear Dome Lid (centered at r=24, c=32, r_rad=10, c_rad=20)
    for r in range(14, 26):
        for c in range(12, 52):
            dr = (r - 24) / 10.0
            dc = (c - 32) / 19.0
            if dr <= 0 and dr*dr + dc*dc <= 1.0:
                grid[r, c] = C['LID_BL']
                if dr < -0.7 or abs(dc) > 0.8: grid[r, c] = C['LID_DK']
    # Dome Rim
    for c in range(10, 54):
        grid[24, c] = C['LID_DK']
        grid[25, c] = C['LID_BL']

    # Cup Body tapering from top (r=26, c=14..50) down to bottom (r=56, c=20..44)
    for r in range(26, 57):
        t = (r - 26) / 30.0
        hw = int(18 - t * 6)
        for c in range(32 - hw, 32 + hw + 1):
            # Milk Tea gradient
            if r <= 30:
                grid[r, c] = C['CREAM']
            elif r <= 40:
                grid[r, c] = C['TEA_L']
            elif r <= 48:
                grid[r, c] = C['TEA_M']
            else:
                grid[r, c] = C['TEA_D']

    # Tapioca Boba Pearls clustered at the bottom (r=48..56, c=20..44)
    pearl_centers = [
        (51, 25), (51, 31), (51, 37), (53, 22), (54, 28), (54, 34), (53, 40),
        (48, 28), (48, 35), (49, 23), (50, 42)
    ]
    for pr, pc in pearl_centers:
        for dr in range(-2, 3):
            for dc in range(-2, 3):
                if dr*dr + dc*dc <= 5:
                    grid[pr+dr, pc+dc] = C['PEARL']
        grid[pr-1, pc-1] = C['PEARL_H'] # spec highlight

    # Cute Chibi Face on Cup (r=35..41, centered at c=32)
    # Eyes (r=36..38, c=27 and c=37)
    grid[36, 27] = C['OUT']
    grid[37, 27] = C['OUT']
    grid[36, 37] = C['OUT']
    grid[37, 37] = C['OUT']
    # W-mouth (happy cat smile)
    grid[38, 31] = C['OUT']
    grid[39, 32] = C['OUT']
    grid[38, 33] = C['OUT']
    # Rosy Blush
    for dr in range(2):
        for dc in range(2):
            grid[38+dr, 24+dc] = C['BLUSH']
            grid[38+dr, 39+dc] = C['BLUSH']
    # Cute little heart on forehead of cup
    for dr, dc in [(0,-1), (0,1), (1,-1), (1,0), (1,1), (2,0)]:
        grid[32+dr, 32+dc] = C['HEART']

    # White Cup Specular Reflection down the left side
    for r in range(28, 54):
        t = (r - 26) / 30.0
        hw = int(18 - t * 6)
        grid[r, 32 - hw + 2] = C['CUP_SHN']

    # Dark Outlines
    outline_mask = np.zeros((64, 64), dtype=bool)
    for r in range(64):
        for c in range(64):
            if grid[r, c, 3] > 0:
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= 64 or nc < 0 or nc >= 64 or grid[nr, nc, 3] == 0:
                        outline_mask[r, c] = True
                        break
    grid[outline_mask] = C['OUT']
    return grid

# ==============================================================================
# MAIN GENERATOR
# ==============================================================================
ARTWORKS = [
    ("prod_animals_0001", "Shiba Inu",         "animals",   draw_shiba_inu),
    ("prod_animals_0002", "Red Panda",         "animals",   draw_red_panda),
    ("prod_nature_0001",  "Fuji Sunset",       "nature",    draw_fuji_sunset),
    ("prod_flowers_0001", "Cherry Blossom",    "flowers",   draw_cherry_blossom),
    ("prod_vehicles_0001","Retro Camper Van",  "vehicles",  draw_camper_van),
    ("prod_food_0001",    "Delicious Ramen",   "food",      draw_delicious_ramen),
    ("prod_buildings_0001","Cozy Lighthouse",  "buildings", draw_cozy_lighthouse),
    ("prod_sports_0001",  "Retro Skateboard",  "sports",    draw_retro_skateboard),
    ("prod_fantasy_0001", "Wizard Potion",     "fantasy",   draw_wizard_potion),
    ("prod_cute_0001",    "Boba Milk Tea",     "cute",      draw_boba_tea),
]

def build_all(output_base: str = "input/production"):
    os.makedirs(output_base, exist_ok=True)
    print(f"Generating {len(ARTWORKS)} pilot master artworks into '{output_base}'...")

    for art_id, title, category, draw_fn in ARTWORKS:
        cat_dir = os.path.join(output_base, category)
        os.makedirs(cat_dir, exist_ok=True)

        png_path = os.path.join(cat_dir, f"{art_id}.png")
        meta_path = os.path.join(cat_dir, f"{art_id}.meta.json")

        # 1. Render image
        arr = draw_fn()
        img = Image.fromarray(arr, mode='RGBA')
        img.save(png_path, 'PNG')

        # 2. Render metadata
        meta = create_meta(title, category)
        with open(meta_path, 'w', encoding='utf-8') as f:
            json.dump(meta, f, indent=2)

        # Count opaque colors
        opaque = arr[arr[:, :, 3] >= 128][:, :3]
        unique_colors = len(set(tuple(p) for p in opaque))
        print(f"  [OK] {art_id}: '{title}' ({category}) -> {img.size[0]}x{img.size[1]}, {unique_colors} colors")

if __name__ == '__main__':
    build_all()
