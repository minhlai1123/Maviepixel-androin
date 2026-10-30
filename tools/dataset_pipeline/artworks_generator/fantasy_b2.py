"""
Production Pixel Artworks Generator - Batch 2: Fantasy
Contains 40 production artworks for 'fantasy' category (prod_fantasy_0011 -> 0050).
Palette sweet spot: 10-16 distinct colors.
Resolution: 64x64 RGBA.
Crisp silhouettes, distinct pixel-art shapes with apply_outline.
"""

import numpy as np
from .common import (
    hex_to_rgba, draw_rect, draw_circle, draw_ellipse,
    draw_line, draw_triangle, draw_ring, apply_outline
)

# 11. FIRE DRAGON (prod_fantasy_0011)
def draw_fire_dragon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#290B07"),
        'LAVA_DK':   hex_to_rgba("#1C1917"),
        'LAVA_GLOW': hex_to_rgba("#EA580C"),
        'SCALE_DK':  hex_to_rgba("#7F1D1D"),
        'SCALE_M':   hex_to_rgba("#B91C1C"),
        'SCALE_LGT': hex_to_rgba("#DC2626"),
        'BELLY_GLD': hex_to_rgba("#F59E0B"),
        'BELLY_LGT': hex_to_rgba("#FDE68A"),
        'HORN_OBS':  hex_to_rgba("#44403C"),
        'EYE_YEL':   hex_to_rgba("#FEF08A"),
        'FIRE_ORNG': hex_to_rgba("#F97316"),
        'FIRE_CORE': hex_to_rgba("#FEF08A"),
    }
    # Volcanic cavern background glow
    draw_rect(grid, 0, 0, 63, 63, C['LAVA_DK'])
    draw_ellipse(grid, 54, 32, 8, 28, C['LAVA_GLOW'])
    # Dragon torso and coiled tail
    draw_ellipse(grid, 36, 28, 14, 16, C['SCALE_M'])
    draw_line(grid, 44, 34, 52, 54, C['SCALE_DK'], 5)
    # Wing spread
    draw_triangle(grid, (10, 16), (32, 28), (14, 44), C['SCALE_DK'])
    draw_triangle(grid, (12, 18), (30, 26), (16, 40), C['SCALE_LGT'])
    # Golden segmented underbelly scales
    draw_ellipse(grid, 38, 24, 10, 8, C['BELLY_GLD'])
    grid[32:44, 22:26] = C['BELLY_LGT']
    # Dragon head with jagged snout
    draw_ellipse(grid, 22, 42, 8, 10, C['SCALE_M'])
    grid[18:24, 44:52] = C['SCALE_LGT']
    # Curled obsidian horns
    draw_line(grid, 18, 38, 8, 32, C['HORN_OBS'], 3)
    draw_line(grid, 20, 36, 12, 28, C['HORN_OBS'], 2)
    # Piercing slit eye
    grid[20, 44] = C['EYE_YEL']
    # Breathing blazing fiery plume
    draw_triangle(grid, (22, 50), (16, 62), (28, 62), C['FIRE_ORNG'])
    draw_line(grid, 22, 52, 22, 60, C['FIRE_CORE'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 12. ICE WYVERN (prod_fantasy_0012)
def draw_ice_wyvern() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#082F49"),
        'GLACIER_D': hex_to_rgba("#0C4A6E"),
        'GLACIER_L': hex_to_rgba("#38BDF8"),
        'BODY_CYAN': hex_to_rgba("#0284C7"),
        'BODY_HI':   hex_to_rgba("#7DD3FC"),
        'BELLY_ICE': hex_to_rgba("#E0F2FE"),
        'WING_MEM':  hex_to_rgba("#BAE6FD"),
        'HORN_ICE':  hex_to_rgba("#F0F9FF"),
        'EYE_CYAN':  hex_to_rgba("#67E8F9"),
        'FROST_BRT': hex_to_rgba("#FFFFFF"),
    }
    # Glacial crag background
    draw_rect(grid, 0, 0, 63, 63, C['GLACIER_D'])
    draw_triangle(grid, (63, 0), (44, 32), (63, 63), C['GLACIER_L'])
    # Wyvern serpentine body
    draw_ellipse(grid, 34, 30, 12, 14, C['BODY_CYAN'])
    draw_line(grid, 40, 36, 54, 52, C['BODY_CYAN'], 4)
    # Sharp ice crystal wings
    draw_triangle(grid, (12, 14), (32, 26), (18, 46), C['WING_MEM'])
    draw_line(grid, 12, 14, 32, 26, C['BODY_HI'], 2)
    # Pale crystalline underbelly
    draw_ellipse(grid, 36, 26, 8, 6, C['BELLY_ICE'])
    # Sleek horned head
    draw_ellipse(grid, 24, 40, 7, 8, C['BODY_CYAN'])
    grid[22:26, 42:48] = C['BODY_HI']
    # Translucent ice horn spikes
    draw_line(grid, 20, 38, 10, 34, C['HORN_ICE'], 2)
    draw_line(grid, 24, 34, 16, 26, C['HORN_ICE'], 2)
    grid[22, 42] = C['EYE_CYAN']
    # Freezing frost breath motes
    grid[24:28, 50:56] = C['FROST_BRT']
    apply_outline(grid, C['OUT'])
    return grid

# 13. MYTHIC GRIFFIN (prod_fantasy_0013)
def draw_mythic_griffin() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'SKY_GOLD':  hex_to_rgba("#FEF3C7"),
        'EAGLE_WHT': hex_to_rgba("#F8FAFC"),
        'EAGLE_SHD': hex_to_rgba("#CBD5E1"),
        'BEAK_GLD':  hex_to_rgba("#F59E0B"),
        'LION_TAWNY':hex_to_rgba("#D97706"),
        'LION_DK':   hex_to_rgba("#92400E"),
        'WING_BRN':  hex_to_rgba("#78350F"),
        'WING_LGT':  hex_to_rgba("#B45309"),
        'TALON_GLD': hex_to_rgba("#FBBF24"),
        'EYE_RUBY':  hex_to_rgba("#DC2626"),
    }
    # Majestic sky backdrop
    draw_rect(grid, 0, 0, 63, 63, C['SKY_GOLD'])
    # Lion muscular hindquarters & tufted tail
    draw_ellipse(grid, 38, 40, 12, 14, C['LION_TAWNY'])
    draw_line(grid, 44, 46, 52, 58, C['LION_DK'], 4)
    grid[52:56, 56:60] = C['LION_TAWNY']
    # Eagle feathery forequarters & head
    draw_ellipse(grid, 32, 24, 10, 10, C['EAGLE_WHT'])
    grid[32:38, 22:30] = C['EAGLE_SHD']
    # Sweeping feathered wings
    draw_triangle(grid, (10, 24), (32, 32), (18, 50), C['WING_BRN'])
    draw_triangle(grid, (12, 26), (30, 30), (20, 44), C['WING_LGT'])
    # Sharp hooked predatory beak
    draw_triangle(grid, (30, 18), (34, 18), (32, 10), C['BEAK_GLD'])
    grid[28, 20] = C['EYE_RUBY']
    # Curved front eagle talons
    draw_line(grid, 42, 20, 52, 18, C['TALON_GLD'], 2)
    draw_line(grid, 42, 26, 52, 24, C['TALON_GLD'], 2)
    apply_outline(grid, C['OUT'])
    return grid

# 14. ROYAL PEGASUS (prod_fantasy_0014)
def draw_royal_pegasus() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_INDIGO':hex_to_rgba("#1E1B4B"),
        'MOON_CYAN': hex_to_rgba("#A5F3FC"),
        'COAT_PURE': hex_to_rgba("#FFFFFF"),
        'COAT_SHD':  hex_to_rgba("#E2E8F0"),
        'MANE_CYAN': hex_to_rgba("#67E8F9"),
        'HOOF_GOLD': hex_to_rgba("#F59E0B"),
        'WING_FEATH':hex_to_rgba("#CBD5E1"),
        'WING_LGT':  hex_to_rgba("#F8FAFC"),
        'EYE_SAPPH': hex_to_rgba("#2563EB"),
    }
    # Night sky with glowing crescent
    draw_rect(grid, 0, 0, 63, 63, C['SKY_INDIGO'])
    draw_circle(grid, 14, 50, 10, C['MOON_CYAN'])
    # Rearing stallion equine body
    draw_ellipse(grid, 36, 32, 12, 16, C['COAT_PURE'])
    grid[38:46, 26:38] = C['COAT_SHD']
    # Arching neck and noble head
    draw_line(grid, 34, 24, 20, 18, C['COAT_PURE'], 6)
    draw_ellipse(grid, 18, 16, 5, 7, C['COAT_PURE'])
    grid[17, 16] = C['EYE_SAPPH']
    # Flowing cyan ethereal mane
    draw_line(grid, 20, 22, 34, 28, C['MANE_CYAN'], 3)
    # Majestic outstretched feathered wings
    draw_triangle(grid, (8, 28), (30, 32), (18, 54), C['WING_FEATH'])
    draw_triangle(grid, (10, 30), (28, 30), (20, 48), C['WING_LGT'])
    # Rearing legs with gold hooves
    draw_line(grid, 40, 22, 52, 18, C['COAT_PURE'], 2)
    grid[52:54, 16:19] = C['HOOF_GOLD']
    draw_line(grid, 42, 36, 56, 36, C['COAT_PURE'], 3)
    grid[56:58, 35:38] = C['HOOF_GOLD']
    apply_outline(grid, C['OUT'])
    return grid

# 15. FOREST CENTAUR (prod_fantasy_0015)
def draw_forest_centaur() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#14532D"),
        'FOREST_DK': hex_to_rgba("#052E16"),
        'FOREST_M':  hex_to_rgba("#166534"),
        'HORSE_BRN': hex_to_rgba("#78350F"),
        'HORSE_SHD': hex_to_rgba("#451A03"),
        'SKIN_WARM': hex_to_rgba("#FBBF24"),
        'SKIN_SHD':  hex_to_rgba("#D97706"),
        'BOW_WOOD':  hex_to_rgba("#A16207"),
        'BOW_STRING':hex_to_rgba("#FEF08A"),
        'HOOF_DK':   hex_to_rgba("#1C1917"),
        'HAIR_BRN':  hex_to_rgba("#581C87"),
    }
    # Deep enchanted ancient forest
    draw_rect(grid, 0, 0, 63, 63, C['FOREST_DK'])
    draw_ellipse(grid, 54, 32, 8, 28, C['FOREST_M'])
    # Horse body and flank
    draw_ellipse(grid, 40, 36, 10, 18, C['HORSE_BRN'])
    grid[42:48, 32:46] = C['HORSE_SHD']
    # Horse legs & dark hooves
    for c in [24, 34, 44]:
        draw_line(grid, 46, c, 58, c, C['HORSE_BRN'], 2)
        grid[58:60, c-1:c+2] = C['HOOF_DK']
    # Human athletic torso rising from withers
    draw_line(grid, 34, 24, 20, 24, C['SKIN_WARM'], 5)
    draw_circle(grid, 16, 24, 4, C['SKIN_WARM'])
    grid[14:18, 21:24] = C['SKIN_SHD']
    grid[12:15, 23:26] = C['HAIR_BRN']
    # Drawn longbow aiming forward
    draw_line(grid, 10, 14, 26, 14, C['BOW_WOOD'], 2)
    draw_line(grid, 10, 14, 18, 22, C['BOW_STRING'], 1)
    draw_line(grid, 26, 14, 18, 22, C['BOW_STRING'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 16. MAJESTIC UNICORN (prod_fantasy_0016)
def draw_majestic_unicorn() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E1B4B"),
        'GLADE_PURP':hex_to_rgba("#2E1065"),
        'GLADE_LGT': hex_to_rgba("#6B21A8"),
        'COAT_WHT':  hex_to_rgba("#FFFFFF"),
        'COAT_SHD':  hex_to_rgba("#E9D5FF"),
        'HORN_GLD':  hex_to_rgba("#FACC15"),
        'HORN_HI':   hex_to_rgba("#FEF08A"),
        'MANE_PINK': hex_to_rgba("#F472B6"),
        'MANE_LGT':  hex_to_rgba("#FBCFE8"),
        'HOOF_GLD':  hex_to_rgba("#F59E0B"),
        'EYE_VIOLET':hex_to_rgba("#9333EA"),
    }
    # Mystical twilight glade
    draw_rect(grid, 0, 0, 63, 63, C['GLADE_PURP'])
    draw_ellipse(grid, 52, 32, 10, 26, C['GLADE_LGT'])
    # Graceful equine flank
    draw_ellipse(grid, 36, 36, 12, 16, C['COAT_WHT'])
    grid[38:46, 30:42] = C['COAT_SHD']
    # Elegant neck & head profile
    draw_line(grid, 34, 28, 20, 20, C['COAT_WHT'], 6)
    draw_ellipse(grid, 18, 16, 5, 7, C['COAT_WHT'])
    grid[17, 16] = C['EYE_VIOLET']
    # Spiraling golden alicorn horn
    draw_line(grid, 16, 14, 4, 10, C['HORN_GLD'], 2)
    grid[6:10, 11] = C['HORN_HI']
    # Pastel flowing pink mane
    draw_line(grid, 18, 22, 36, 30, C['MANE_PINK'], 3)
    grid[22:30, 24:28] = C['MANE_LGT']
    # Slender legs with golden cloven hooves
    draw_line(grid, 42, 28, 56, 26, C['COAT_WHT'], 2)
    grid[56:58, 25:28] = C['HOOF_GLD']
    draw_line(grid, 42, 42, 56, 44, C['COAT_WHT'], 2)
    grid[56:58, 43:46] = C['HOOF_GLD']
    apply_outline(grid, C['OUT'])
    return grid

# 17. STONE GOLEM (prod_fantasy_0017)
def draw_stone_golem() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'DUNGEON_DK':hex_to_rgba("#27272A"),
        'STONE_DK':  hex_to_rgba("#3F3F46"),
        'STONE_M':   hex_to_rgba("#71717A"),
        'STONE_HI':  hex_to_rgba("#A1A1AA"),
        'RUNE_CYAN': hex_to_rgba("#06B6D4"),
        'RUNE_GLOW': hex_to_rgba("#67E8F9"),
        'MOSS_GRN':  hex_to_rgba("#15803D"),
        'CORE_HI':   hex_to_rgba("#E0F2FE"),
    }
    # Subterranean dungeon chamber
    draw_rect(grid, 0, 0, 63, 63, C['DUNGEON_DK'])
    # Massive boulder shoulders and chest
    draw_rect(grid, 22, 14, 40, 50, C['STONE_M'])
    grid[34:40, 16:48] = C['STONE_DK']
    grid[22:26, 16:48] = C['STONE_HI']
    # Heavy stone boulder arms
    draw_ellipse(grid, 34, 10, 10, 6, C['STONE_M'])
    draw_ellipse(grid, 34, 54, 10, 6, C['STONE_M'])
    # Thick column legs
    draw_rect(grid, 40, 20, 58, 30, C['STONE_DK'])
    draw_rect(grid, 40, 34, 58, 44, C['STONE_DK'])
    # Small stone head nestled between shoulders
    draw_rect(grid, 12, 24, 22, 40, C['STONE_M'])
    grid[12:15, 26:38] = C['STONE_HI']
    # Glowing arcane rune glyphs carved into chest
    draw_line(grid, 26, 32, 36, 32, C['RUNE_CYAN'], 2)
    draw_line(grid, 31, 24, 31, 40, C['RUNE_CYAN'], 2)
    grid[30:32, 31:33] = C['CORE_HI']
    # Glowing rune eyes
    grid[16, 28] = C['RUNE_GLOW']
    grid[16, 36] = C['RUNE_GLOW']
    # Ancient moss patches on shoulders
    grid[20:24, 16:22] = C['MOSS_GRN']
    apply_outline(grid, C['OUT'])
    return grid

# 18. FOREST TREANT (prod_fantasy_0018)
def draw_forest_treant() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'FOREST_BG': hex_to_rgba("#064E3B"),
        'BARK_DK':   hex_to_rgba("#451A03"),
        'BARK_M':    hex_to_rgba("#78350F"),
        'BARK_HI':   hex_to_rgba("#9A3412"),
        'FOLIAGE_DK':hex_to_rgba("#14532D"),
        'FOLIAGE_M': hex_to_rgba("#16A34A"),
        'FOLIAGE_HI':hex_to_rgba("#4ADE80"),
        'EYE_AMBER': hex_to_rgba("#F59E0B"),
        'FLOWER_PNK':hex_to_rgba("#EC4899"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['FOREST_BG'])
    # Massive ancient oak trunk body
    draw_rect(grid, 24, 20, 56, 44, C['BARK_M'])
    grid[28:56, 20:26] = C['BARK_DK']
    grid[28:56, 38:44] = C['BARK_HI']
    # Gnarled root feet anchoring into ground
    draw_triangle(grid, (56, 14), (56, 28), (62, 10), C['BARK_DK'])
    draw_triangle(grid, (56, 36), (56, 50), (62, 54), C['BARK_DK'])
    # Gnarled branch arms raised
    draw_line(grid, 26, 20, 14, 8, C['BARK_M'], 4)
    draw_line(grid, 26, 44, 14, 56, C['BARK_M'], 4)
    # Lush leafy canopy crown on head
    draw_circle(grid, 14, 32, 14, C['FOLIAGE_DK'])
    draw_circle(grid, 12, 32, 11, C['FOLIAGE_M'])
    grid[6:12, 26:38] = C['FOLIAGE_HI']
    # Wise glowing tree eyes hollowed into bark
    grid[30, 28] = C['EYE_AMBER']
    grid[30, 36] = C['EYE_AMBER']
    # Little blooming wild flowers on branch
    grid[12, 10] = C['FLOWER_PNK']
    grid[12, 54] = C['FLOWER_PNK']
    apply_outline(grid, C['OUT'])
    return grid

# 19. FIERY PHOENIX (prod_fantasy_0019)
def draw_fiery_phoenix() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#450A0A"),
        'ASH_BG':    hex_to_rgba("#18181B"),
        'EMBER_DK':  hex_to_rgba("#7F1D1D"),
        'FLAME_RED': hex_to_rgba("#DC2626"),
        'FLAME_ORNG':hex_to_rgba("#EA580C"),
        'FLAME_YEL': hex_to_rgba("#FACC15"),
        'CORE_WHT':  hex_to_rgba("#FEF08A"),
        'BEAK_GLD':  hex_to_rgba("#F59E0B"),
        'EYE_RUBY':  hex_to_rgba("#B91C1C"),
        'SPARK_HI':  hex_to_rgba("#FFFFFF"),
    }
    # Dark volcanic ash backdrop
    draw_rect(grid, 0, 0, 63, 63, C['ASH_BG'])
    draw_ellipse(grid, 48, 32, 12, 26, C['EMBER_DK'])
    # Slender firebird body
    draw_ellipse(grid, 34, 32, 12, 8, C['FLAME_RED'])
    grid[28:40, 30:34] = C['FLAME_ORNG']
    # Ascending flared flame wings
    draw_triangle(grid, (8, 12), (32, 26), (22, 44), C['FLAME_RED'])
    draw_triangle(grid, (10, 14), (30, 28), (20, 38), C['FLAME_ORNG'])
    draw_triangle(grid, (12, 18), (28, 28), (18, 32), C['FLAME_YEL'])
    draw_triangle(grid, (8, 52), (32, 38), (22, 20), C['FLAME_RED'])
    draw_triangle(grid, (10, 50), (30, 36), (20, 26), C['FLAME_ORNG'])
    draw_triangle(grid, (12, 46), (28, 36), (18, 32), C['FLAME_YEL'])
    # Flowing tail feathers trailing fire
    draw_line(grid, 44, 32, 60, 24, C['FLAME_ORNG'], 2)
    draw_line(grid, 44, 32, 62, 32, C['FLAME_YEL'], 2)
    draw_line(grid, 44, 32, 60, 40, C['FLAME_ORNG'], 2)
    # Radiant crested head
    draw_circle(grid, 22, 32, 5, C['FLAME_ORNG'])
    grid[20:24, 31:33] = C['CORE_WHT']
    grid[21, 34] = C['EYE_RUBY']
    # Sharp gold beak
    draw_triangle(grid, (20, 37), (24, 37), (22, 42), C['BEAK_GLD'])
    # Floating embers
    grid[14, 18] = C['SPARK_HI']
    grid[16, 46] = C['SPARK_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 20. SEA LEVIATHAN (prod_fantasy_0020)
def draw_sea_leviathan() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#082F49"),
        'ABYSS_DK':  hex_to_rgba("#0C4A6E"),
        'SEA_M':     hex_to_rgba("#0284C7"),
        'FOAM_WHT':  hex_to_rgba("#E0F2FE"),
        'SCALE_DK':  hex_to_rgba("#064E3B"),
        'SCALE_TEAL':hex_to_rgba("#0D9488"),
        'SCALE_LGT': hex_to_rgba("#2DD4BF"),
        'FIN_CYAN':  hex_to_rgba("#38BDF8"),
        'DORSAL_SPK':hex_to_rgba("#A7F3D0"),
        'EYE_YEL':   hex_to_rgba("#FACC15"),
    }
    # Stormy oceanic abyss with surging waves
    draw_rect(grid, 0, 0, 63, 63, C['ABYSS_DK'])
    draw_ellipse(grid, 44, 32, 14, 30, C['SEA_M'])
    grid[38:42, 0:64] = C['FOAM_WHT']
    # Giant undulating sea serpent coils
    draw_ellipse(grid, 34, 20, 10, 14, C['SCALE_TEAL'])
    grid[32:38, 16:24] = C['SCALE_LGT']
    draw_ellipse(grid, 38, 44, 10, 14, C['SCALE_TEAL'])
    grid[36:42, 40:48] = C['SCALE_LGT']
    # Ferocious horned head rising from deep
    draw_ellipse(grid, 22, 28, 8, 10, C['SCALE_DK'])
    grid[18:24, 24:32] = C['SCALE_TEAL']
    grid[19, 26] = C['EYE_YEL']
    # Jagged dorsal ridge spines
    draw_triangle(grid, (24, 18), (28, 18), (20, 12), C['DORSAL_SPK'])
    draw_triangle(grid, (28, 42), (32, 42), (24, 48), C['DORSAL_SPK'])
    # Spined side fins
    draw_triangle(grid, (36, 10), (42, 10), (40, 2), C['FIN_CYAN'])
    apply_outline(grid, C['OUT'])
    return grid

# 21. DEEP SEA KRAKEN (prod_fantasy_0021)
def draw_deep_sea_kraken() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E1B4B"),
        'DEEP_DK':   hex_to_rgba("#0F172A"),
        'WATER_M':   hex_to_rgba("#1E3A8A"),
        'KRAKEN_DK': hex_to_rgba("#581C87"),
        'KRAKEN_M':  hex_to_rgba("#7E22CE"),
        'KRAKEN_L':  hex_to_rgba("#A855F7"),
        'SUCKER_PNK':hex_to_rgba("#F472B6"),
        'SUCKER_LGT':hex_to_rgba("#FBCFE8"),
        'EYE_GOLD':  hex_to_rgba("#FACC15"),
        'PUPIL_BLK': hex_to_rgba("#09090B"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DEEP_DK'])
    draw_ellipse(grid, 48, 32, 14, 30, C['WATER_M'])
    # Enormous cephalopod mantle dome
    draw_circle(grid, 24, 32, 14, C['KRAKEN_M'])
    grid[14:22, 26:38] = C['KRAKEN_L']
    grid[28:34, 22:42] = C['KRAKEN_DK']
    # Writhing tentacles encircling outward
    for angle_offset in [-18, -10, 10, 18]:
        draw_line(grid, 34, 32 + angle_offset//2, 54, 32 + angle_offset, C['KRAKEN_M'], 4)
        draw_circle(grid, 44, 32 + angle_offset, 2, C['SUCKER_PNK'])
        grid[44, 32 + angle_offset] = C['SUCKER_LGT']
    # Malevolent unblinking ancient eye
    draw_circle(grid, 26, 32, 5, C['EYE_GOLD'])
    draw_ellipse(grid, 26, 32, 4, 2, C['PUPIL_BLK'])
    apply_outline(grid, C['OUT'])
    return grid

# 22. BASILISK SERPENT (prod_fantasy_0022)
def draw_basilisk_serpent() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#064E3B"),
        'CAVE_GRY':  hex_to_rgba("#1F2937"),
        'CAVE_DK':   hex_to_rgba("#111827"),
        'SCALE_DK':  hex_to_rgba("#065F46"),
        'SCALE_M':   hex_to_rgba("#059669"),
        'SCALE_LGT': hex_to_rgba("#34D399"),
        'CREST_RED': hex_to_rgba("#DC2626"),
        'CREST_HI':  hex_to_rgba("#F87171"),
        'EYE_PETRI': hex_to_rgba("#FDE047"),
        'FANG_WHT':  hex_to_rgba("#F8FAFC"),
    }
    # Stony lair cave floor
    draw_rect(grid, 0, 0, 63, 63, C['CAVE_DK'])
    draw_ellipse(grid, 48, 32, 12, 28, C['CAVE_GRY'])
    # Coiled reptilian serpent body
    draw_ring(grid, 38, 32, 14, 5, C['SCALE_M'])
    grid[34:42, 20:25] = C['SCALE_LGT']
    grid[34:42, 39:44] = C['SCALE_DK']
    # Upright hooded king viper head
    draw_ellipse(grid, 22, 32, 10, 8, C['SCALE_M'])
    grid[18:24, 28:36] = C['SCALE_LGT']
    # Crowned rooster-like reptilian crest
    draw_triangle(grid, (14, 32), (18, 28), (18, 36), C['CREST_RED'])
    grid[15:18, 31:34] = C['CREST_HI']
    # Petrifying glowing yellow slit eyes
    grid[22, 29] = C['EYE_PETRI']
    grid[22, 35] = C['EYE_PETRI']
    # Gaping venomous fangs
    grid[28, 30] = C['FANG_WHT']
    grid[28, 34] = C['FANG_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 23. GOLDEN CHIMERA (prod_fantasy_0023)
def draw_golden_chimera() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#451A03"),
        'CLIFF_DK':  hex_to_rgba("#292524"),
        'LION_GOLD': hex_to_rgba("#D97706"),
        'LION_HI':   hex_to_rgba("#FBBF24"),
        'MANE_DK':   hex_to_rgba("#92400E"),
        'GOAT_GRY':  hex_to_rgba("#64748B"),
        'GOAT_HORN': hex_to_rgba("#334155"),
        'SNAKE_GRN': hex_to_rgba("#16A34A"),
        'SNAKE_HI':  hex_to_rgba("#86EFAC"),
        'EYE_RUBY':  hex_to_rgba("#DC2626"),
    }
    # Mountaintop crag
    draw_rect(grid, 0, 0, 63, 63, C['CLIFF_DK'])
    # Tawny lion body
    draw_ellipse(grid, 36, 30, 12, 16, C['LION_GOLD'])
    grid[32:40, 24:36] = C['LION_HI']
    # Mane & noble lion head
    draw_circle(grid, 26, 20, 9, C['MANE_DK'])
    draw_circle(grid, 26, 20, 6, C['LION_GOLD'])
    grid[25, 18] = C['EYE_RUBY']
    # Horned goat head rising from spine
    draw_ellipse(grid, 24, 38, 6, 6, C['GOAT_GRY'])
    draw_line(grid, 20, 36, 12, 34, C['GOAT_HORN'], 2)
    # Serpent tail rearing up behind
    draw_line(grid, 42, 42, 28, 52, C['SNAKE_GRN'], 3)
    grid[26:30, 50:54] = C['SNAKE_HI']
    # Sturdy paws
    for c in [18, 28, 38]: draw_line(grid, 44, c, 54, c, C['LION_GOLD'], 3)
    apply_outline(grid, C['OUT'])
    return grid

# 24. CERBERUS HOUND (prod_fantasy_0024)
def draw_cerberus_hound() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'HADES_DK':  hex_to_rgba("#27272A"),
        'COAL_BLK':  hex_to_rgba("#09090B"),
        'HOUND_DK':  hex_to_rgba("#3F3F46"),
        'HOUND_HI':  hex_to_rgba("#52525B"),
        'COLLAR_STL':hex_to_rgba("#94A3B8"),
        'SPIKE_HI':  hex_to_rgba("#F1F5F9"),
        'EYE_FLAME': hex_to_rgba("#EF4444"),
        'FANG_WHT':  hex_to_rgba("#FFFFFF"),
    }
    # Gates of Underworld background
    draw_rect(grid, 0, 0, 63, 63, C['HADES_DK'])
    # Muscular shadowy hound torso
    draw_ellipse(grid, 38, 32, 12, 16, C['COAL_BLK'])
    grid[34:42, 26:38] = C['HOUND_DK']
    # Left, Center, Right snarling dog heads
    draw_circle(grid, 24, 20, 7, C['COAL_BLK'])
    draw_circle(grid, 20, 32, 8, C['COAL_BLK'])
    draw_circle(grid, 24, 44, 7, C['COAL_BLK'])
    grid[22:26, 18:22] = C['HOUND_HI']
    grid[18:22, 30:34] = C['HOUND_HI']
    grid[22:26, 42:46] = C['HOUND_HI']
    # Spiked iron collars
    draw_line(grid, 29, 16, 31, 24, C['COLLAR_STL'], 2)
    draw_line(grid, 26, 28, 28, 36, C['COLLAR_STL'], 2)
    draw_line(grid, 29, 40, 31, 48, C['COLLAR_STL'], 2)
    grid[28, 20] = C['SPIKE_HI']
    grid[25, 32] = C['SPIKE_HI']
    grid[28, 44] = C['SPIKE_HI']
    # Six glowing hellfire eyes
    grid[23, 18] = C['EYE_FLAME']
    grid[23, 22] = C['EYE_FLAME']
    grid[19, 30] = C['EYE_FLAME']
    grid[19, 34] = C['EYE_FLAME']
    grid[23, 42] = C['EYE_FLAME']
    grid[23, 46] = C['EYE_FLAME']
    # Snarling white fangs
    grid[28, 20] = C['FANG_WHT']
    grid[25, 32] = C['FANG_WHT']
    grid[28, 44] = C['FANG_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 25. WINGED VALKYRIE (prod_fantasy_0025)
def draw_winged_valkyrie() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A30"),
        'AURORA_DK': hex_to_rgba("#1E1B4B"),
        'AURORA_CYN':hex_to_rgba("#06B6D4"),
        'ARMOR_SILV':hex_to_rgba("#CBD5E1"),
        'ARMOR_HI':  hex_to_rgba("#F8FAFC"),
        'ARMOR_GLD': hex_to_rgba("#F59E0B"),
        'WING_WHT':  hex_to_rgba("#E2E8F0"),
        'WING_HI':   hex_to_rgba("#FFFFFF"),
        'SPEAR_STL': hex_to_rgba("#94A3B8"),
        'HAIR_BLOND':hex_to_rgba("#FDE047"),
    }
    # Aurora borealis sky
    draw_rect(grid, 0, 0, 63, 63, C['AURORA_DK'])
    grid[8:16, 0:64] = C['AURORA_CYN']
    # Outstretched swan feathered wings
    draw_triangle(grid, (12, 10), (32, 24), (20, 42), C['WING_WHT'])
    draw_triangle(grid, (14, 12), (30, 24), (20, 36), C['WING_HI'])
    draw_triangle(grid, (12, 54), (32, 40), (20, 22), C['WING_WHT'])
    draw_triangle(grid, (14, 52), (30, 40), (20, 28), C['WING_HI'])
    # Silver plate breastplate & gold belt
    draw_rect(grid, 26, 26, 42, 38, C['ARMOR_SILV'])
    grid[26:34, 28:36] = C['ARMOR_HI']
    grid[38:41, 26:38] = C['ARMOR_GLD']
    # Winged maiden helm & blond tresses
    draw_circle(grid, 20, 32, 5, C['ARMOR_SILV'])
    grid[16:24, 24:28] = C['HAIR_BLOND']
    draw_triangle(grid, (16, 26), (20, 26), (12, 22), C['WING_HI'])
    draw_triangle(grid, (16, 38), (20, 38), (12, 42), C['WING_HI'])
    # Radiant polearm spear upright
    draw_line(grid, 8, 44, 56, 44, C['SPEAR_STL'], 2)
    draw_triangle(grid, (6, 44), (12, 41), (12, 47), C['ARMOR_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 26. NECROMANCER STAFF (prod_fantasy_0026)
def draw_necromancer_staff() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'CRYPT_DK':  hex_to_rgba("#09090B"),
        'WOOD_EBONY':hex_to_rgba("#27272A"),
        'WOOD_HI':   hex_to_rgba("#52525B"),
        'SKULL_BONE':hex_to_rgba("#E2E8F0"),
        'SKULL_SHD': hex_to_rgba("#94A3B8"),
        'ORB_GREEN': hex_to_rgba("#22C55E"),
        'ORB_GLOW':  hex_to_rgba("#86EFAC"),
        'RUNE_VIO':  hex_to_rgba("#A855F7"),
    }
    # Crypt shadows
    draw_rect(grid, 0, 0, 63, 63, C['CRYPT_DK'])
    # Gnarled twisted staff shaft
    draw_line(grid, 18, 32, 58, 32, C['WOOD_EBONY'], 4)
    grid[22:54, 31] = C['WOOD_HI']
    # Carved human skull mounted on top
    draw_circle(grid, 14, 32, 7, C['SKULL_BONE'])
    grid[15:19, 28:36] = C['SKULL_SHD']
    # Dark hollow eye sockets
    grid[13, 29] = C['CRYPT_DK']
    grid[13, 35] = C['CRYPT_DK']
    # Levitating fel green necrotic orb above skull
    draw_circle(grid, 6, 32, 4, C['ORB_GREEN'])
    grid[5:7, 31:33] = C['ORB_GLOW']
    # Whispering ghostly purple runes floating
    grid[24, 26] = C['RUNE_VIO']
    grid[34, 38] = C['RUNE_VIO']
    grid[44, 26] = C['RUNE_VIO']
    apply_outline(grid, C['OUT'])
    return grid

# 27. ENCHANTED ELVEN BOW (prod_fantasy_0027)
def draw_enchanted_elven_bow() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#064E3B"),
        'CANOPY_DK': hex_to_rgba("#022C22"),
        'WOOD_PALE': hex_to_rgba("#D1D5DB"),
        'WOOD_HI':   hex_to_rgba("#F9FAFB"),
        'VINE_EMER': hex_to_rgba("#059669"),
        'LEAF_LGT':  hex_to_rgba("#34D399"),
        'STRING_CYN':hex_to_rgba("#38BDF8"),
        'STRING_HI': hex_to_rgba("#E0F2FE"),
        'ARROW_FEAT':hex_to_rgba("#A7F3D0"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['CANOPY_DK'])
    # Curving recurve elven bow stave
    draw_ellipse(grid, 32, 24, 24, 10, C['WOOD_PALE'])
    grid[10:54, 18:24] = C['CANOPY_DK'] # Hollow out curve
    grid[12:52, 23:26] = C['WOOD_HI']
    # Living ivy vines coiling stave tips
    grid[10:14, 23:26] = C['VINE_EMER']
    grid[50:54, 23:26] = C['VINE_EMER']
    grid[11, 27] = C['LEAF_LGT']
    grid[51, 27] = C['LEAF_LGT']
    # Glowing moon-spun silken bowstring
    draw_line(grid, 8, 24, 56, 24, C['STRING_CYN'], 1)
    grid[30:34, 24] = C['STRING_HI']
    # Nocked enchanted crystal arrow
    draw_line(grid, 32, 14, 32, 46, C['WOOD_HI'], 2)
    grid[31:33, 14:18] = C['ARROW_FEAT']
    apply_outline(grid, C['OUT'])
    return grid

# 28. DWARVEN BATTLEAXE (prod_fantasy_0028)
def draw_dwarven_battleaxe() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'FORGE_DK':  hex_to_rgba("#27272A"),
        'STEEL_DK':  hex_to_rgba("#475569"),
        'STEEL_M':   hex_to_rgba("#94A3B8"),
        'STEEL_HI':  hex_to_rgba("#E2E8F0"),
        'GOLD_TRIM': hex_to_rgba("#F59E0B"),
        'GOLD_HI':   hex_to_rgba("#FDE047"),
        'HANDLE_BRN':hex_to_rgba("#78350F"),
        'LEATHER_DK':hex_to_rgba("#451A03"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['FORGE_DK'])
    # Sturdy ashwood haft with crossed leather wrap
    draw_line(grid, 10, 32, 58, 32, C['HANDLE_BRN'], 4)
    grid[30:46, 31:34] = C['LEATHER_DK']
    # Heavy double-bladed crescent steel axe heads
    draw_triangle(grid, (12, 12), (28, 12), (20, 32), C['STEEL_M'])
    draw_triangle(grid, (12, 52), (28, 52), (20, 32), C['STEEL_M'])
    grid[12:28, 10:14] = C['STEEL_HI']
    grid[12:28, 50:54] = C['STEEL_HI']
    # Engraved dwarven runic gold inlay bands
    draw_rect(grid, 18, 30, 22, 34, C['GOLD_TRIM'])
    grid[19, 31:33] = C['GOLD_HI']
    # Pommel spike
    draw_triangle(grid, (56, 32), (62, 30), (62, 34), C['STEEL_DK'])
    apply_outline(grid, C['OUT'])
    return grid

# 29. PALADIN HOLY SHIELD (prod_fantasy_0029)
def draw_paladin_holy_shield() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'CHURCH_DK': hex_to_rgba("#1E293B"),
        'STEEL_SHD': hex_to_rgba("#64748B"),
        'STEEL_M':   hex_to_rgba("#CBD5E1"),
        'STEEL_HI':  hex_to_rgba("#F8FAFC"),
        'GOLD_DK':   hex_to_rgba("#B45309"),
        'GOLD_M':    hex_to_rgba("#F59E0B"),
        'GOLD_HI':   hex_to_rgba("#FEF08A"),
        'SUN_RAY':   hex_to_rgba("#FDE68A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['CHURCH_DK'])
    # Kite-shaped polished plate shield
    draw_rect(grid, 12, 16, 34, 48, C['STEEL_M'])
    draw_triangle(grid, (34, 16), (34, 48), (54, 32), C['STEEL_M'])
    grid[14:34, 18:32] = C['STEEL_HI']
    grid[14:34, 33:46] = C['STEEL_SHD']
    # Ornate gilded gold border trim
    draw_rect(grid, 12, 16, 15, 48, C['GOLD_M'])
    draw_rect(grid, 12, 16, 34, 19, C['GOLD_M'])
    draw_rect(grid, 12, 45, 34, 48, C['GOLD_M'])
    # Radiant holy sunburst cross in center
    draw_rect(grid, 20, 30, 36, 34, C['GOLD_M'])
    draw_rect(grid, 26, 24, 30, 40, C['GOLD_M'])
    draw_circle(grid, 28, 32, 4, C['GOLD_HI'])
    grid[27:29, 31:33] = C['SUN_RAY']
    apply_outline(grid, C['OUT'])
    return grid

# 30. SPELLBOOK OF RUNES (prod_fantasy_0030)
def draw_spellbook_of_runes() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E1B4B"),
        'DESK_DK':   hex_to_rgba("#0F172A"),
        'LEATH_DK':  hex_to_rgba("#311042"),
        'LEATH_M':   hex_to_rgba("#581C87"),
        'LEATH_LGT': hex_to_rgba("#7E22CE"),
        'PAGE_PARCH':hex_to_rgba("#FEF3C7"),
        'PAGE_SHD':  hex_to_rgba("#FDE68A"),
        'GOLD_CORNER':hex_to_rgba("#F59E0B"),
        'RUNE_CYAN': hex_to_rgba("#06B6D4"),
        'RUNE_HI':   hex_to_rgba("#67E8F9"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DESK_DK'])
    # Open spellbook parchment folios
    draw_rect(grid, 18, 10, 48, 54, C['LEATH_M'])
    # Open dual parchment pages
    draw_rect(grid, 20, 12, 46, 31, C['PAGE_PARCH'])
    draw_rect(grid, 20, 33, 46, 52, C['PAGE_PARCH'])
    grid[20:46, 30:34] = C['PAGE_SHD']
    # Brass decorative corner guards
    grid[18:22, 10:14] = C['GOLD_CORNER']
    grid[18:22, 50:54] = C['GOLD_CORNER']
    grid[44:48, 10:14] = C['GOLD_CORNER']
    grid[44:48, 50:54] = C['GOLD_CORNER']
    # Glowing magical runes on page surfaces
    draw_ring(grid, 33, 21, 6, 1, C['RUNE_CYAN'])
    grid[33, 21] = C['RUNE_HI']
    for r in [24, 28, 32, 36, 40]:
        draw_line(grid, r, 36, r, 48, C['RUNE_CYAN'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 31. WIZARD CRYSTAL BALL (prod_fantasy_0031)
def draw_wizard_crystal_ball() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'DRAPE_PURP':hex_to_rgba("#2E1065"),
        'STAND_GLD': hex_to_rgba("#B45309"),
        'STAND_HI':  hex_to_rgba("#F59E0B"),
        'ORB_DK':    hex_to_rgba("#0C4A6E"),
        'ORB_CYAN':  hex_to_rgba("#0284C7"),
        'ORB_LGT':   hex_to_rgba("#38BDF8"),
        'MIST_VIO':  hex_to_rgba("#C084FC"),
        'SPEC_WHT':  hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['DRAPE_PURP'])
    # Ornate clawed brass pedestal stand
    draw_ellipse(grid, 50, 32, 6, 16, C['STAND_GLD'])
    grid[48:51, 22:42] = C['STAND_HI']
    # Perfectly spherical translucent glass orb
    draw_circle(grid, 28, 32, 18, C['ORB_CYAN'])
    draw_circle(grid, 26, 30, 14, C['ORB_LGT'])
    grid[34:44, 22:42] = C['ORB_DK']
    # Swirling violet prophecy mist in core
    draw_ellipse(grid, 26, 32, 6, 8, C['MIST_VIO'])
    # Curved brilliant specular glare
    grid[16:20, 22:26] = C['SPEC_WHT']
    grid[15, 25] = C['SPEC_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 32. MANA POTION BOTTLE (prod_fantasy_0032)
def draw_mana_potion_bottle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SHELF_DK':  hex_to_rgba("#1E1B4B"),
        'CORK_BRN':  hex_to_rgba("#78350F"),
        'CORK_LGT':  hex_to_rgba("#B45309"),
        'GLASS_DK':  hex_to_rgba("#1E3A8A"),
        'MANA_DEEP': hex_to_rgba("#1D4ED8"),
        'MANA_BLU':  hex_to_rgba("#3B82F6"),
        'MANA_CYN':  hex_to_rgba("#60A5FA"),
        'BUBBLE_WHT':hex_to_rgba("#BFDBFE"),
        'GLASS_HI':  hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['SHELF_DK'])
    # Cork stopper
    draw_rect(grid, 10, 28, 16, 36, C['CORK_BRN'])
    grid[10:13, 29:35] = C['CORK_LGT']
    # Narrow glass neck
    draw_rect(grid, 16, 29, 24, 35, C['GLASS_DK'])
    # Spherical flask bottle
    draw_circle(grid, 40, 32, 18, C['GLASS_DK'])
    # Glowing blue liquid mana contents
    draw_circle(grid, 42, 32, 15, C['MANA_BLU'])
    grid[44:54, 20:44] = C['MANA_DEEP']
    grid[32:38, 22:42] = C['MANA_CYN']
    # Fizzing magical bubbles
    grid[38, 28] = C['BUBBLE_WHT']
    grid[44, 36] = C['BUBBLE_WHT']
    grid[48, 26] = C['BUBBLE_WHT']
    # Vertical glass sheen highlight
    draw_ellipse(grid, 38, 22, 10, 2, C['GLASS_HI'])
    apply_outline(grid, C['OUT'])
    return grid

# 33. HEALTH ELIXIR FLASK (prod_fantasy_0033)
def draw_health_elixir_flask() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'WALL_PURP': hex_to_rgba("#581C87"),
        'WOOD_SHELF':hex_to_rgba("#451A03"),
        'CANDLE_WHT':hex_to_rgba("#FEF9C3"),
        'CANDLE_FLM':hex_to_rgba("#F59E0B"),
        'CORK_BRN':  hex_to_rgba("#78350F"),
        'CORK_HI':   hex_to_rgba("#9A3412"),
        'GLASS_RIM': hex_to_rgba("#475569"),
        'POTION_DK': hex_to_rgba("#991B1B"),
        'POTION_RED':hex_to_rgba("#DC2626"),
        'POTION_HI': hex_to_rgba("#F87171"),
        'HEART_GLOW':hex_to_rgba("#FECACA"),
        'GLASS_SPEC':hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 48, 63, C['WALL_PURP'])
    draw_rect(grid, 49, 0, 63, 63, C['WOOD_SHELF'])
    # Glowing magical candle on left shelf
    draw_rect(grid, 34, 8, 48, 14, C['CANDLE_WHT'])
    draw_triangle(grid, (28, 11), (34, 9), (34, 13), C['CANDLE_FLM'])
    # Cork with wax seal
    draw_rect(grid, 8, 28, 14, 36, C['CORK_BRN'])
    grid[8:10, 29:35] = C['CORK_HI']
    # Square faceted crystal flask
    draw_rect(grid, 14, 29, 22, 35, C['GLASS_RIM'])
    draw_rect(grid, 22, 18, 54, 46, C['GLASS_RIM'])
    # Vibrant crimson ruby healing draught
    draw_rect(grid, 26, 20, 52, 44, C['POTION_RED'])
    grid[44:52, 20:44] = C['POTION_DK']
    grid[26:32, 20:44] = C['POTION_HI']
    # Pulsing heart emblem in potion
    draw_circle(grid, 36, 30, 3, C['HEART_GLOW'])
    draw_circle(grid, 36, 34, 3, C['HEART_GLOW'])
    draw_triangle(grid, (36, 27), (36, 37), (43, 32), C['HEART_GLOW'])
    # Edge crystal reflection
    draw_line(grid, 24, 20, 52, 20, C['GLASS_SPEC'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 34. FLOATING CASTLE ISLAND (prod_fantasy_0034)
def draw_floating_castle_island() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'SKY_AZURE': hex_to_rgba("#38BDF8"),
        'CLOUD_WHT': hex_to_rgba("#F0F9FF"),
        'ROCK_DK':   hex_to_rgba("#475569"),
        'ROCK_M':    hex_to_rgba("#64748B"),
        'GRASS_GRN': hex_to_rgba("#15803D"),
        'WALL_WHT':  hex_to_rgba("#E2E8F0"),
        'ROOF_BLU':  hex_to_rgba("#2563EB"),
        'FALL_CYAN': hex_to_rgba("#67E8F9"),
    }
    # Azure airy sky
    draw_rect(grid, 0, 0, 63, 63, C['SKY_AZURE'])
    draw_ellipse(grid, 56, 16, 6, 20, C['CLOUD_WHT'])
    draw_ellipse(grid, 58, 48, 6, 20, C['CLOUD_WHT'])
    # Inverted conical floating rock island
    draw_triangle(grid, (34, 10), (34, 54), (58, 32), C['ROCK_DK'])
    grid[34:42, 14:50] = C['ROCK_M']
    # Verdant green plateau on top
    draw_ellipse(grid, 34, 32, 4, 22, C['GRASS_GRN'])
    # Cascading waterfall tumbling into sky
    draw_line(grid, 36, 24, 56, 24, C['FALL_CYAN'], 2)
    # Fairytale white castle towers & spires
    draw_rect(grid, 18, 26, 32, 38, C['WALL_WHT'])
    draw_rect(grid, 22, 20, 32, 25, C['WALL_WHT'])
    draw_rect(grid, 22, 39, 32, 44, C['WALL_WHT'])
    # Conical royal blue roofs
    draw_triangle(grid, (10, 32), (18, 25), (18, 39), C['ROOF_BLU'])
    draw_triangle(grid, (16, 22), (22, 19), (22, 26), C['ROOF_BLU'])
    draw_triangle(grid, (16, 42), (22, 38), (22, 45), C['ROOF_BLU'])
    apply_outline(grid, C['OUT'])
    return grid

# 35. WIZARD TOWER MOON (prod_fantasy_0035)
def draw_wizard_tower_moon() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'NIGHT_DK':  hex_to_rgba("#1E1B4B"),
        'MOON_YEL':  hex_to_rgba("#FEF08A"),
        'MOON_CRAT': hex_to_rgba("#FDE047"),
        'STONE_DK':  hex_to_rgba("#334155"),
        'STONE_M':   hex_to_rgba("#64748B"),
        'ROOF_PURP': hex_to_rgba("#7E22CE"),
        'WINDOW_YEL':hex_to_rgba("#FACC15"),
        'MAGIC_SPK': hex_to_rgba("#A855F7"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['NIGHT_DK'])
    # Giant luminous full moon behind tower
    draw_circle(grid, 24, 38, 16, C['MOON_YEL'])
    draw_circle(grid, 20, 42, 3, C['MOON_CRAT'])
    # Tall cylindrical stone observatory tower
    draw_rect(grid, 20, 18, 63, 34, C['STONE_DK'])
    grid[22:63, 22:30] = C['STONE_M']
    # Conical purple sorcerer conical roof
    draw_triangle(grid, (4, 26), (20, 14), (20, 38), C['ROOF_PURP'])
    # Glowing arched observation windows
    draw_rect(grid, 28, 24, 34, 28, C['WINDOW_YEL'])
    draw_rect(grid, 42, 24, 48, 28, C['WINDOW_YEL'])
    # Swirling arcane particles from roof spire
    grid[2, 26] = C['MAGIC_SPK']
    grid[6, 32] = C['MAGIC_SPK']
    apply_outline(grid, C['OUT'])
    return grid

# 36. MAGIC PORTAL GATE (prod_fantasy_0036)
def draw_magic_portal_gate() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'ABYSS_BG':  hex_to_rgba("#18181B"),
        'PILLAR_DK': hex_to_rgba("#3F3F46"),
        'PILLAR_M':  hex_to_rgba("#71717A"),
        'PILLAR_HI': hex_to_rgba("#A1A1AA"),
        'VORTEX_DK': hex_to_rgba("#4338CA"),
        'VORTEX_CYN':hex_to_rgba("#06B6D4"),
        'VORTEX_WHT':hex_to_rgba("#E0F2FE"),
        'RUNE_PURP': hex_to_rgba("#C084FC"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ABYSS_BG'])
    # Ancient stone monolithic pillars
    draw_rect(grid, 12, 10, 58, 20, C['PILLAR_M'])
    draw_rect(grid, 12, 44, 58, 54, C['PILLAR_M'])
    draw_rect(grid, 8, 8, 16, 56, C['PILLAR_M'])
    grid[12:58, 10:13] = C['PILLAR_HI']
    grid[12:58, 51:54] = C['PILLAR_DK']
    # Swirling energetic event horizon vortex
    draw_ellipse(grid, 35, 32, 20, 10, C['VORTEX_DK'])
    draw_ellipse(grid, 35, 32, 14, 7, C['VORTEX_CYN'])
    draw_ellipse(grid, 35, 32, 6, 3, C['VORTEX_WHT'])
    # Arcane glyphs on arch
    grid[11, 24] = C['RUNE_PURP']
    grid[11, 32] = C['RUNE_PURP']
    grid[11, 40] = C['RUNE_PURP']
    apply_outline(grid, C['OUT'])
    return grid

# 37. TREASURE DRAGON HOARD (prod_fantasy_0037)
def draw_treasure_dragon_hoard() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'CAVE_WALL': hex_to_rgba("#292524"),
        'GOLD_DK':   hex_to_rgba("#B45309"),
        'GOLD_M':    hex_to_rgba("#F59E0B"),
        'GOLD_HI':   hex_to_rgba("#FDE047"),
        'CHEST_BRN': hex_to_rgba("#78350F"),
        'IRON_BANDS':hex_to_rgba("#475569"),
        'RUBY_RED':  hex_to_rgba("#DC2626"),
        'EMER_GRN':  hex_to_rgba("#16A34A"),
        'SAPPH_BLU': hex_to_rgba("#2563EB"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['CAVE_WALL'])
    # Massive pile of shimmering gold coins
    draw_ellipse(grid, 46, 32, 16, 28, C['GOLD_DK'])
    draw_ellipse(grid, 44, 32, 13, 25, C['GOLD_M'])
    grid[38:46, 16:48] = C['GOLD_HI']
    # Open wooden treasure chest overflowing
    draw_rect(grid, 22, 22, 38, 42, C['CHEST_BRN'])
    draw_line(grid, 22, 24, 38, 24, C['IRON_BANDS'], 2)
    draw_line(grid, 22, 40, 38, 40, C['IRON_BANDS'], 2)
    grid[24:30, 24:40] = C['GOLD_HI']
    # Precious cut gemstones glittering
    grid[42, 22] = C['RUBY_RED']
    grid[46, 36] = C['EMER_GRN']
    grid[40, 42] = C['SAPPH_BLU']
    grid[26, 32] = C['RUBY_RED']
    apply_outline(grid, C['OUT'])
    return grid

# 38. MAGIC CAULDRON BUBBLES (prod_fantasy_0038)
def draw_magic_cauldron_bubbles() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'HUT_DK':    hex_to_rgba("#18181B"),
        'IRON_DK':   hex_to_rgba("#27272A"),
        'IRON_M':    hex_to_rgba("#3F3F46"),
        'IRON_HI':   hex_to_rgba("#71717A"),
        'SLIME_DK':  hex_to_rgba("#15803D"),
        'SLIME_GRN': hex_to_rgba("#22C55E"),
        'SLIME_HI':  hex_to_rgba("#86EFAC"),
        'FIRE_ORNG': hex_to_rgba("#EA580C"),
        'FIRE_YEL':  hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['HUT_DK'])
    # Crackling fire pit underneath
    draw_triangle(grid, (50, 22), (58, 16), (58, 28), C['FIRE_ORNG'])
    draw_triangle(grid, (48, 32), (58, 26), (58, 38), C['FIRE_YEL'])
    draw_triangle(grid, (50, 42), (58, 36), (58, 48), C['FIRE_ORNG'])
    # Heavy cast-iron cauldron belly & rim
    draw_ellipse(grid, 36, 32, 14, 20, C['IRON_M'])
    grid[30:46, 16:24] = C['IRON_HI']
    grid[30:46, 40:48] = C['IRON_DK']
    draw_ellipse(grid, 24, 32, 4, 18, C['IRON_HI'])
    # Bubbling green witch's brew
    draw_ellipse(grid, 24, 32, 3, 16, C['SLIME_GRN'])
    grid[23:25, 24:40] = C['SLIME_HI']
    # Floating frothing potion bubbles
    draw_circle(grid, 16, 26, 3, C['SLIME_GRN'])
    draw_circle(grid, 12, 36, 2, C['SLIME_HI'])
    draw_circle(grid, 8, 28, 2, C['SLIME_GRN'])
    apply_outline(grid, C['OUT'])
    return grid

# 39. FAIRY IN BOTTLE (prod_fantasy_0039)
def draw_fairy_in_bottle() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0C1A30"),
        'NIGHT_DK':  hex_to_rgba("#0F172A"),
        'CORK_BRN':  hex_to_rgba("#78350F"),
        'GLASS_RIM': hex_to_rgba("#38BDF8"),
        'GLASS_PALE':hex_to_rgba("#E0F2FE"),
        'FAIRY_GLOW':hex_to_rgba("#FEF08A"),
        'FAIRY_PNK': hex_to_rgba("#F472B6"),
        'WING_CYAN': hex_to_rgba("#A5F3FC"),
        'WING_WHT':  hex_to_rgba("#FFFFFF"),
        'SPARKLE':   hex_to_rgba("#FDE047"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['NIGHT_DK'])
    # Cork top with string tie
    draw_rect(grid, 8, 28, 14, 36, C['CORK_BRN'])
    # Glass corked potion jar
    draw_rect(grid, 14, 29, 20, 35, C['GLASS_RIM'])
    draw_rect(grid, 20, 18, 54, 46, C['GLASS_RIM'])
    grid[22:52, 20:44] = C['NIGHT_DK']
    # Glowing fairy body suspended inside
    draw_circle(grid, 34, 32, 6, C['FAIRY_GLOW'])
    draw_circle(grid, 34, 32, 3, C['FAIRY_PNK'])
    # Gossamer glowing fairy wings
    draw_ellipse(grid, 30, 26, 4, 3, C['WING_CYAN'])
    draw_ellipse(grid, 30, 38, 4, 3, C['WING_CYAN'])
    grid[30, 26] = C['WING_WHT']
    grid[30, 38] = C['WING_WHT']
    # Pixie dust motes inside glass
    grid[26, 24] = C['SPARKLE']
    grid[42, 38] = C['SPARKLE']
    grid[44, 26] = C['SPARKLE']
    # Vertical glass reflection
    draw_line(grid, 22, 20, 52, 20, C['GLASS_PALE'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 40. FAIRY RING MUSHROOM (prod_fantasy_0040)
def draw_fairy_ring_mushroom() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#052E16"),
        'SKY_NIGHT': hex_to_rgba("#0F172A"),
        'MOON_YEL':  hex_to_rgba("#FEF08A"),
        'MOSS_DK':   hex_to_rgba("#064E3B"),
        'MOSS_M':    hex_to_rgba("#047857"),
        'CAP_RED':   hex_to_rgba("#DC2626"),
        'CAP_HI':    hex_to_rgba("#EF4444"),
        'DOT_WHT':   hex_to_rgba("#F8FAFC"),
        'STEM_CREAM':hex_to_rgba("#FEF3C7"),
        'STEM_SHD':  hex_to_rgba("#FDE68A"),
        'SPORE_CYAN':hex_to_rgba("#67E8F9"),
    }
    # Night sky above, moss lawn below
    draw_rect(grid, 0, 0, 24, 63, C['SKY_NIGHT'])
    draw_rect(grid, 25, 0, 63, 63, C['MOSS_DK'])
    # Crescent moon in upper sky
    draw_circle(grid, 10, 50, 6, C['MOON_YEL'])
    draw_circle(grid, 9, 48, 5, C['SKY_NIGHT'])
    draw_ellipse(grid, 44, 32, 14, 26, C['MOSS_M'])
    # Small baby mushroom on the left
    draw_rect(grid, 40, 14, 50, 18, C['STEM_CREAM'])
    draw_circle(grid, 38, 16, 6, C['CAP_RED'])
    grid[36, 16] = C['DOT_WHT']
    # Large central amanita muscaria toadstool
    draw_rect(grid, 32, 28, 52, 36, C['STEM_CREAM'])
    grid[32:52, 34:37] = C['STEM_SHD']
    # Broad parasol red cap
    draw_circle(grid, 26, 32, 14, C['CAP_RED'])
    grid[26:36, 18:46] = C['CAP_RED']
    grid[16:24, 24:40] = C['CAP_HI']
    # White poisonous fairy warts
    grid[20, 26] = C['DOT_WHT']
    grid[18, 34] = C['DOT_WHT']
    grid[24, 22] = C['DOT_WHT']
    grid[24, 40] = C['DOT_WHT']
    grid[26, 31] = C['DOT_WHT']
    # Glowing magical spores drifting
    grid[8, 14] = C['SPORE_CYAN']
    grid[10, 36] = C['SPORE_CYAN']
    grid[6, 26] = C['SPORE_CYAN']
    grid[14, 22] = C['SPORE_CYAN']
    apply_outline(grid, C['OUT'])
    return grid

# 41. WORLD TREE YGGDRASIL (prod_fantasy_0041)
def draw_world_tree_yggdrasil() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#022C22"),
        'COSMOS_DK': hex_to_rgba("#0F172A"),
        'BARK_DK':   hex_to_rgba("#451A03"),
        'BARK_M':    hex_to_rgba("#78350F"),
        'BARK_HI':   hex_to_rgba("#B45309"),
        'LEAF_TEAL': hex_to_rgba("#0D9488"),
        'LEAF_EMER': hex_to_rgba("#10B981"),
        'LEAF_HI':   hex_to_rgba("#6EE7B7"),
        'ROOT_GLOW': hex_to_rgba("#38BDF8"),
        'STAR_WHT':  hex_to_rgba("#F8FAFC"),
    }
    # Cosmic starry void
    draw_rect(grid, 0, 0, 63, 63, C['COSMOS_DK'])
    grid[6, 12] = C['STAR_WHT']
    grid[10, 52] = C['STAR_WHT']
    # Immense celestial trunk spanning realms
    draw_line(grid, 18, 32, 54, 32, C['BARK_M'], 8)
    grid[22:50, 31:33] = C['BARK_HI']
    grid[22:50, 28:30] = C['BARK_DK']
    # Deep luminous roots touching cosmic well
    draw_line(grid, 50, 32, 62, 18, C['BARK_DK'], 4)
    draw_line(grid, 50, 32, 62, 46, C['BARK_DK'], 4)
    grid[58:62, 16:20] = C['ROOT_GLOW']
    grid[58:62, 44:48] = C['ROOT_GLOW']
    # Vast celestial crown foliage
    draw_circle(grid, 16, 32, 16, C['LEAF_TEAL'])
    draw_circle(grid, 14, 32, 12, C['LEAF_EMER'])
    grid[6:12, 26:38] = C['LEAF_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 42. MOON TEMPLE ARCH (prod_fantasy_0042)
def draw_moon_temple_arch() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0B0F19"),
        'NIGHT_DK':  hex_to_rgba("#1E1B4B"),
        'MARBLE_DK': hex_to_rgba("#64748B"),
        'MARBLE_M':  hex_to_rgba("#CBD5E1"),
        'MARBLE_HI': hex_to_rgba("#F8FAFC"),
        'MOON_SILV': hex_to_rgba("#E0F2FE"),
        'BEAM_CYAN': hex_to_rgba("#38BDF8"),
        'STAIR_DK':  hex_to_rgba("#475569"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['NIGHT_DK'])
    # Silver full moon centered behind arch
    draw_circle(grid, 22, 32, 12, C['MOON_SILV'])
    # Moonlight shaft descending
    draw_triangle(grid, (22, 32), (56, 16), (56, 48), C['BEAM_CYAN'])
    # Tiered marble temple stairs
    draw_rect(grid, 52, 12, 62, 52, C['STAIR_DK'])
    draw_rect(grid, 48, 16, 52, 48, C['MARBLE_M'])
    # Fluted classical Greek arch pillars
    draw_rect(grid, 18, 18, 48, 24, C['MARBLE_M'])
    draw_rect(grid, 18, 40, 48, 46, C['MARBLE_M'])
    grid[18:48, 19] = C['MARBLE_HI']
    grid[18:48, 41] = C['MARBLE_HI']
    grid[18:48, 23] = C['MARBLE_DK']
    grid[18:48, 45] = C['MARBLE_DK']
    # Semicircular pediment arch
    draw_ring(grid, 18, 32, 14, 4, C['MARBLE_M'])
    grid[4:10, 24:40] = C['MARBLE_HI']
    apply_outline(grid, C['OUT'])
    return grid

# 43. EXCALIBUR IN STONE (prod_fantasy_0043)
def draw_excalibur_in_stone() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'GLADE_DK':  hex_to_rgba("#14532D"),
        'BOULDER_DK':hex_to_rgba("#334155"),
        'BOULDER_M': hex_to_rgba("#64748B"),
        'BOULDER_HI':hex_to_rgba("#94A3B8"),
        'STEEL_SHD': hex_to_rgba("#CBD5E1"),
        'STEEL_HI':  hex_to_rgba("#FFFFFF"),
        'GOLD_HILT': hex_to_rgba("#F59E0B"),
        'RUBY_POM':  hex_to_rgba("#DC2626"),
        'SUNBEAM':   hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['GLADE_DK'])
    # Holy heavenly sunbeam illuminating stone
    draw_triangle(grid, (0, 32), (58, 18), (58, 46), C['SUNBEAM'])
    # Massive rugged mossy granite anvil stone
    draw_polygon = draw_triangle
    draw_rect(grid, 36, 16, 58, 48, C['BOULDER_M'])
    grid[46:58, 16:48] = C['BOULDER_DK']
    grid[36:40, 18:46] = C['BOULDER_HI']
    # Sword blade plunged deep into stone cleft
    draw_line(grid, 18, 32, 40, 32, C['STEEL_HI'], 3)
    grid[18:40, 33] = C['STEEL_SHD']
    # Golden crossguard and wire-wrapped grip
    draw_line(grid, 18, 24, 18, 40, C['GOLD_HILT'], 2)
    draw_line(grid, 10, 32, 18, 32, C['GOLD_HILT'], 2)
    # Ruby-inset pommel
    draw_circle(grid, 9, 32, 2, C['RUBY_POM'])
    apply_outline(grid, C['OUT'])
    return grid

# 44. GOLDEN CHALICE GRAIL (prod_fantasy_0044)
def draw_golden_chalice_grail() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1C1917"),
        'TEMPLE_DK': hex_to_rgba("#1E1B4B"),
        'ALTAR_WHT': hex_to_rgba("#E2E8F0"),
        'GOLD_DK':   hex_to_rgba("#B45309"),
        'GOLD_M':    hex_to_rgba("#F59E0B"),
        'GOLD_HI':   hex_to_rgba("#FDE047"),
        'GOLD_SHINE':hex_to_rgba("#FEF08A"),
        'WINE_RED':  hex_to_rgba("#991B1B"),
        'GEM_SAPPH': hex_to_rgba("#2563EB"),
        'GEM_EMER':  hex_to_rgba("#16A34A"),
    }
    draw_rect(grid, 0, 0, 46, 63, C['TEMPLE_DK'])
    draw_rect(grid, 47, 0, 63, 63, C['ALTAR_WHT'])
    # Broad circular tiered chalice foot
    draw_ellipse(grid, 52, 32, 4, 16, C['GOLD_DK'])
    grid[50:52, 20:44] = C['GOLD_HI']
    # Slender fluted stem with central knop
    draw_line(grid, 34, 32, 52, 32, C['GOLD_M'], 4)
    draw_circle(grid, 42, 32, 4, C['GOLD_HI'])
    # Deep hemispherical golden cup bowl
    draw_circle(grid, 24, 32, 14, C['GOLD_M'])
    grid[22:38, 20:30] = C['GOLD_HI']
    grid[22:38, 34:44] = C['GOLD_DK']
    draw_ellipse(grid, 14, 32, 4, 14, C['WINE_RED'])
    # Inset jewels adorning rim
    grid[20, 24] = C['GEM_SAPPH']
    grid[20, 32] = C['GEM_EMER']
    grid[20, 40] = C['GEM_SAPPH']
    # Brilliant gleam sparkle
    grid[16, 22] = C['GOLD_SHINE']
    apply_outline(grid, C['OUT'])
    return grid

# 45. RUNESTONE MONOLITH (prod_fantasy_0045)
def draw_runestone_monolith() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#064E3B"),
        'HEATH_DK':  hex_to_rgba("#0F172A"),
        'GRASS_GRN': hex_to_rgba("#14532D"),
        'STONE_DK':  hex_to_rgba("#334155"),
        'STONE_M':   hex_to_rgba("#64748B"),
        'STONE_HI':  hex_to_rgba("#94A3B8"),
        'RUNE_CYAN': hex_to_rgba("#06B6D4"),
        'RUNE_GLOW': hex_to_rgba("#67E8F9"),
        'MOON_PALE': hex_to_rgba("#E2E8F0"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['HEATH_DK'])
    draw_rect(grid, 48, 0, 63, 63, C['GRASS_GRN'])
    # Pale crescent moon in sky
    draw_circle(grid, 12, 50, 6, C['MOON_PALE'])
    # Tapered vertical granite standing menhir
    draw_rect(grid, 16, 24, 52, 40, C['STONE_M'])
    grid[16:52, 24:28] = C['STONE_HI']
    grid[16:52, 36:40] = C['STONE_DK']
    draw_triangle(grid, (10, 32), (16, 24), (16, 40), C['STONE_HI'])
    # Glowing elder futhark runes etched down face
    for r in [22, 28, 34, 40, 46]:
        draw_line(grid, r, 30, r, 34, C['RUNE_CYAN'], 2)
        grid[r, 32] = C['RUNE_GLOW']
    apply_outline(grid, C['OUT'])
    return grid

# 46. HOURGLASS OF TIME (prod_fantasy_0046)
def draw_hourglass_of_time() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#1E1B4B"),
        'COSMIC_DK': hex_to_rgba("#0F172A"),
        'NEBULA_PURP':hex_to_rgba("#581C87"),
        'WING_WHT':  hex_to_rgba("#F8FAFC"),
        'WING_SHD':  hex_to_rgba("#CBD5E1"),
        'GOLD_PLATE':hex_to_rgba("#F59E0B"),
        'GOLD_HI':   hex_to_rgba("#FEF08A"),
        'GLASS_RIM': hex_to_rgba("#38BDF8"),
        'SAND_CYAN': hex_to_rgba("#06B6D4"),
        'SAND_HI':   hex_to_rgba("#E0F2FE"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['COSMIC_DK'])
    draw_circle(grid, 32, 32, 22, C['NEBULA_PURP'])
    # Feathered wings spreading from hourglass waist
    draw_triangle(grid, (14, 6), (34, 26), (22, 28), C['WING_WHT'])
    draw_triangle(grid, (18, 8), (34, 26), (24, 26), C['WING_SHD'])
    draw_triangle(grid, (14, 58), (34, 38), (22, 36), C['WING_WHT'])
    draw_triangle(grid, (18, 56), (34, 38), (24, 38), C['WING_SHD'])
    # Gilded star-inlaid top and bottom plates
    draw_ellipse(grid, 12, 32, 3, 14, C['GOLD_PLATE'])
    grid[11:13, 22:42] = C['GOLD_HI']
    draw_ellipse(grid, 52, 32, 3, 14, C['GOLD_PLATE'])
    grid[51:53, 22:42] = C['GOLD_HI']
    # Dual crystal glass bulbs
    draw_triangle(grid, (14, 22), (14, 42), (32, 32), C['GLASS_RIM'])
    draw_triangle(grid, (50, 22), (50, 42), (32, 32), C['GLASS_RIM'])
    # Glowing magical cyan chronos sands
    draw_triangle(grid, (18, 26), (18, 38), (28, 32), C['SAND_CYAN'])
    draw_line(grid, 28, 32, 46, 32, C['SAND_HI'], 1)
    draw_triangle(grid, (42, 28), (42, 36), (48, 32), C['SAND_CYAN'])
    apply_outline(grid, C['OUT'])
    return grid

# 47. WITCH HAT & WAND (prod_fantasy_0047)
def draw_witch_hat_wand() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#09090B"),
        'ATTIC_DK':  hex_to_rgba("#1E1B4B"),
        'FELT_DK':   hex_to_rgba("#18181B"),
        'FELT_M':    hex_to_rgba("#311042"),
        'FELT_HI':   hex_to_rgba("#581C87"),
        'BAND_PURP': hex_to_rgba("#7E22CE"),
        'BUCKLE_GLD':hex_to_rgba("#F59E0B"),
        'WAND_WOOD': hex_to_rgba("#78350F"),
        'STAR_YEL':  hex_to_rgba("#FEF08A"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ATTIC_DK'])
    # Slanted magical wand with glowing star tip
    draw_line(grid, 20, 10, 56, 46, C['WAND_WOOD'], 2)
    draw_circle(grid, 18, 8, 4, C['STAR_YEL'])
    # Wide curled brim of witch hat
    draw_ellipse(grid, 44, 34, 6, 24, C['FELT_DK'])
    grid[42:45, 16:52] = C['FELT_M']
    # Crooked peaked conical crown
    draw_triangle(grid, (12, 28), (42, 22), (42, 46), C['FELT_M'])
    grid[20:38, 26:34] = C['FELT_HI']
    # Violet ribbon band & brass buckle
    draw_rect(grid, 38, 22, 42, 46, C['BAND_PURP'])
    draw_rect(grid, 38, 31, 42, 37, C['BUCKLE_GLD'])
    apply_outline(grid, C['OUT'])
    return grid

# 48. CRYSTAL CAVE GEODE (prod_fantasy_0048)
def draw_crystal_cave_geode() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'ROCK_DK':   hex_to_rgba("#27272A"),
        'ROCK_M':    hex_to_rgba("#3F3F46"),
        'AMETH_DK':  hex_to_rgba("#581C87"),
        'AMETH_M':   hex_to_rgba("#7E22CE"),
        'AMETH_LGT': hex_to_rgba("#A855F7"),
        'AMETH_HI':  hex_to_rgba("#E9D5FF"),
        'QUARTZ_WHT':hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['ROCK_DK'])
    # Outer rough volcanic rock rind
    draw_ellipse(grid, 32, 32, 22, 26, C['ROCK_M'])
    # Inner hollow cavern packed with amethyst crystal clusters
    draw_ellipse(grid, 32, 32, 16, 20, C['AMETH_DK'])
    # Jagged hexagonal crystal prisms jutting toward center
    for r, c in [(22, 24), (22, 40), (42, 24), (42, 40), (32, 18), (32, 46)]:
        draw_circle(grid, r, c, 5, C['AMETH_M'])
        grid[r-2:r+1, c-2:c+1] = C['AMETH_LGT']
        grid[r, c] = C['AMETH_HI']
    # Central sparkling quartz cluster
    grid[31:33, 31:33] = C['QUARTZ_WHT']
    apply_outline(grid, C['OUT'])
    return grid

# 49. MAGIC MIRROR (prod_fantasy_0049)
def draw_magic_mirror() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#0F172A"),
        'WALL_DK':   hex_to_rgba("#1E1B4B"),
        'FRAME_DK':  hex_to_rgba("#B45309"),
        'FRAME_GLD': hex_to_rgba("#F59E0B"),
        'FRAME_HI':  hex_to_rgba("#FDE047"),
        'GLASS_DK':  hex_to_rgba("#0C4A6E"),
        'GLASS_CYN': hex_to_rgba("#0284C7"),
        'FACE_MIST': hex_to_rgba("#A5F3FC"),
        'SPEC_WHT':  hex_to_rgba("#FFFFFF"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['WALL_DK'])
    # Ornate oval baroque gilded frame
    draw_ellipse(grid, 32, 32, 24, 18, C['FRAME_DK'])
    draw_ellipse(grid, 32, 32, 22, 16, C['FRAME_GLD'])
    grid[10:14, 28:36] = C['FRAME_HI'] # Crown crest on frame
    # Mystical deep glass mirror surface
    draw_ellipse(grid, 32, 32, 18, 12, C['GLASS_DK'])
    draw_ellipse(grid, 32, 32, 14, 9, C['GLASS_CYN'])
    # Ethereal floating spectral face mask in glass
    draw_ellipse(grid, 30, 32, 6, 4, C['FACE_MIST'])
    grid[28, 30] = C['GLASS_DK']
    grid[28, 34] = C['GLASS_DK']
    grid[33, 32] = C['GLASS_DK']
    # Diagonal glass reflection streak
    draw_line(grid, 20, 26, 42, 38, C['SPEC_WHT'], 1)
    apply_outline(grid, C['OUT'])
    return grid

# 50. ALCHEMIST ALEMBIC (prod_fantasy_0050)
def draw_alchemist_alembic() -> np.ndarray:
    grid = np.zeros((64, 64, 4), dtype=np.uint8)
    C = {
        'OUT':       hex_to_rgba("#18181B"),
        'LAB_DK':    hex_to_rgba("#27272A"),
        'STAND_STL': hex_to_rgba("#64748B"),
        'GLASS_RIM': hex_to_rgba("#94A3B8"),
        'BOIL_FLASK':hex_to_rgba("#7C3AED"),
        'LIQ_VIOLET':hex_to_rgba("#A855F7"),
        'TUBE_CYAN': hex_to_rgba("#38BDF8"),
        'COND_DROP': hex_to_rgba("#E0F2FE"),
        'BURNER_ORNG':hex_to_rgba("#EA580C"),
        'BURNER_YEL':hex_to_rgba("#FACC15"),
    }
    draw_rect(grid, 0, 0, 63, 63, C['LAB_DK'])
    # Bunsen burner flame beneath retort
    draw_triangle(grid, (50, 20), (56, 16), (56, 24), C['BURNER_ORNG'])
    grid[52:55, 18:22] = C['BURNER_YEL']
    # Iron retort stand
    draw_line(grid, 18, 10, 58, 10, C['STAND_STL'], 2)
    draw_line(grid, 42, 10, 42, 28, C['STAND_STL'], 2)
    # Glass boiling cucurbit globe
    draw_circle(grid, 38, 20, 10, C['GLASS_RIM'])
    draw_circle(grid, 39, 20, 8, C['LIQ_VIOLET'])
    grid[42:47, 14:26] = C['BOIL_FLASK']
    # Long coiled condenser swan neck tube
    draw_line(grid, 28, 20, 22, 32, C['GLASS_RIM'], 2)
    draw_line(grid, 22, 32, 40, 46, C['TUBE_CYAN'], 2)
    # Receiving collection vial with distilled drops
    draw_rect(grid, 40, 44, 56, 52, C['GLASS_RIM'])
    grid[46:54, 46:50] = C['COND_DROP']
    apply_outline(grid, C['OUT'])
    return grid

FANTASY_B2_ARTWORKS = [
    ("prod_fantasy_0011", "Fire Dragon",             "fantasy", draw_fire_dragon),
    ("prod_fantasy_0012", "Ice Wyvern",               "fantasy", draw_ice_wyvern),
    ("prod_fantasy_0013", "Mythic Griffin",           "fantasy", draw_mythic_griffin),
    ("prod_fantasy_0014", "Royal Pegasus",            "fantasy", draw_royal_pegasus),
    ("prod_fantasy_0015", "Forest Centaur",           "fantasy", draw_forest_centaur),
    ("prod_fantasy_0016", "Majestic Unicorn",         "fantasy", draw_majestic_unicorn),
    ("prod_fantasy_0017", "Stone Golem",              "fantasy", draw_stone_golem),
    ("prod_fantasy_0018", "Forest Treant",            "fantasy", draw_forest_treant),
    ("prod_fantasy_0019", "Fiery Phoenix",            "fantasy", draw_fiery_phoenix),
    ("prod_fantasy_0020", "Sea Leviathan",            "fantasy", draw_sea_leviathan),
    ("prod_fantasy_0021", "Deep Sea Kraken",          "fantasy", draw_deep_sea_kraken),
    ("prod_fantasy_0022", "Basilisk Serpent",         "fantasy", draw_basilisk_serpent),
    ("prod_fantasy_0023", "Golden Chimera",           "fantasy", draw_golden_chimera),
    ("prod_fantasy_0024", "Cerberus Hound",           "fantasy", draw_cerberus_hound),
    ("prod_fantasy_0025", "Winged Valkyrie",          "fantasy", draw_winged_valkyrie),
    ("prod_fantasy_0026", "Necromancer Staff",        "fantasy", draw_necromancer_staff),
    ("prod_fantasy_0027", "Enchanted Elven Bow",      "fantasy", draw_enchanted_elven_bow),
    ("prod_fantasy_0028", "Dwarven Battleaxe",        "fantasy", draw_dwarven_battleaxe),
    ("prod_fantasy_0029", "Paladin Holy Shield",      "fantasy", draw_paladin_holy_shield),
    ("prod_fantasy_0030", "Spellbook of Runes",       "fantasy", draw_spellbook_of_runes),
    ("prod_fantasy_0031", "Wizard Crystal Ball",      "fantasy", draw_wizard_crystal_ball),
    ("prod_fantasy_0032", "Mana Potion Bottle",       "fantasy", draw_mana_potion_bottle),
    ("prod_fantasy_0033", "Health Elixir Flask",      "fantasy", draw_health_elixir_flask),
    ("prod_fantasy_0034", "Floating Castle Island",   "fantasy", draw_floating_castle_island),
    ("prod_fantasy_0035", "Wizard Tower Moon",        "fantasy", draw_wizard_tower_moon),
    ("prod_fantasy_0036", "Magic Portal Gate",        "fantasy", draw_magic_portal_gate),
    ("prod_fantasy_0037", "Treasure Dragon Hoard",    "fantasy", draw_treasure_dragon_hoard),
    ("prod_fantasy_0038", "Magic Cauldron Bubbles",   "fantasy", draw_magic_cauldron_bubbles),
    ("prod_fantasy_0039", "Fairy in Bottle",          "fantasy", draw_fairy_in_bottle),
    ("prod_fantasy_0040", "Fairy Ring Mushroom",      "fantasy", draw_fairy_ring_mushroom),
    ("prod_fantasy_0041", "World Tree Yggdrasil",     "fantasy", draw_world_tree_yggdrasil),
    ("prod_fantasy_0042", "Moon Temple Arch",         "fantasy", draw_moon_temple_arch),
    ("prod_fantasy_0043", "Excalibur in Stone",       "fantasy", draw_excalibur_in_stone),
    ("prod_fantasy_0044", "Golden Chalice Grail",     "fantasy", draw_golden_chalice_grail),
    ("prod_fantasy_0045", "Runestone Monolith",       "fantasy", draw_runestone_monolith),
    ("prod_fantasy_0046", "Hourglass of Time",        "fantasy", draw_hourglass_of_time),
    ("prod_fantasy_0047", "Witch Hat & Wand",         "fantasy", draw_witch_hat_wand),
    ("prod_fantasy_0048", "Crystal Cave Geode",       "fantasy", draw_crystal_cave_geode),
    ("prod_fantasy_0049", "Magic Mirror",             "fantasy", draw_magic_mirror),
    ("prod_fantasy_0050", "Alchemist Alembic",        "fantasy", draw_alchemist_alembic),
]
